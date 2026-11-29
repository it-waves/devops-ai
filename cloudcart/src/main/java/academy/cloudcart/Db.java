package academy.cloudcart;

import com.google.gson.Gson;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import java.util.ArrayList;
import java.util.List;
import java.util.logging.Logger;

/** Optional PostgreSQL storage for orders. Off unless DB_URL is set (environment variable or system property). */
public class Db {
    private static final Logger LOG = Logger.getLogger(Db.class.getName());
    private final Gson gson = new Gson();
    private final String url, user, password;

    public Db(String url, String user, String password) {
        this.url = url; this.user = user; this.password = password;
        try { Class.forName("org.postgresql.Driver"); } catch (ClassNotFoundException e) { LOG.warning("PostgreSQL driver not found"); }
    }

    /** Reads DB_URL, DB_USER and DB_PASSWORD. Returns null when DB_URL is not set. */
    public static Db fromEnv() {
        String url = env("DB_URL");
        if (url == null || url.isBlank()) return null;
        return new Db(url, env("DB_USER"), env("DB_PASSWORD"));
    }

    private static String env(String key) { String v = System.getenv(key); return v != null ? v : System.getProperty(key); }

    private Connection open() throws SQLException {
        java.util.Properties p = new java.util.Properties();
        if (user != null) p.setProperty("user", user);
        if (password != null) p.setProperty("password", password);
        p.setProperty("connectTimeout", "3");   // seconds: fail fast when the database is down
        p.setProperty("socketTimeout", "5");
        return DriverManager.getConnection(url, p);
    }

    /** True when the database answers. Creates the orders table on first success. */
    public boolean ping() {
        try (Connection c = open(); Statement s = c.createStatement()) {
            s.execute("create table if not exists orders (id text primary key, email text not null, placed_at text not null, body text not null)");
            return true;
        } catch (SQLException e) {
            LOG.warning("database check failed: " + e.getMessage());
            return false;
        }
    }

    public int count() {
        try (Connection c = open(); Statement s = c.createStatement(); ResultSet r = s.executeQuery("select count(*) from orders")) {
            r.next(); return r.getInt(1);
        } catch (SQLException e) { throw new IllegalStateException("database unavailable: " + e.getMessage()); }
    }

    public int nextNumber() {
        try (Connection c = open(); Statement s = c.createStatement();
             ResultSet r = s.executeQuery("select coalesce(max(cast(substr(id, 4) as integer)), 1000) + 1 from orders")) {
            r.next(); return r.getInt(1);
        } catch (SQLException e) { throw new IllegalStateException("database unavailable: " + e.getMessage()); }
    }

    public void save(String email, OrderService.Order o) {
        try (Connection c = open(); PreparedStatement p = c.prepareStatement("insert into orders (id, email, placed_at, body) values (?, ?, ?, ?)")) {
            p.setString(1, o.id()); p.setString(2, email); p.setString(3, o.placedAt()); p.setString(4, gson.toJson(o));
            p.executeUpdate();
        } catch (SQLException e) { throw new IllegalStateException("database unavailable: " + e.getMessage()); }
    }

    /** Newest first. */
    public List<OrderService.Order> forUser(String email) {
        List<OrderService.Order> out = new ArrayList<>();
        try (Connection c = open(); PreparedStatement p = c.prepareStatement("select body from orders where email = ? order by placed_at desc, id desc")) {
            p.setString(1, email);
            try (ResultSet r = p.executeQuery()) { while (r.next()) out.add(gson.fromJson(r.getString(1), OrderService.Order.class)); }
        } catch (SQLException e) { throw new IllegalStateException("database unavailable: " + e.getMessage()); }
        return out;
    }
}
