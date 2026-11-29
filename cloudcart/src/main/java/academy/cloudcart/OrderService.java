package academy.cloudcart;

import java.time.Instant;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.concurrent.atomic.AtomicInteger;

/** Turns a cart into an order: checks stock, takes it, and remembers the order. */
public class OrderService {
    public record Line(int productId, String name, int priceCents, int quantity) { }
    public record Order(String id, String placedAt, String name, String address, String city, String zip,
                        List<Line> lines, int subtotalCents, int shippingCents, int taxCents, int totalCents) { }

    private final Catalog catalog;
    private final AtomicInteger next = new AtomicInteger(1001);
    private final Map<String, List<Order>> byUser = new ConcurrentHashMap<>();
    private final Db db;

    public OrderService(Catalog catalog) { this(catalog, null); }
    public OrderService(Catalog catalog, Db db) { this.catalog = catalog; this.db = db; }

    public Db db() { return db; }

    public int count() { return db != null ? db.count() : byUser.values().stream().mapToInt(List::size).sum(); }

    /** Newest first. */
    public List<Order> forUser(String email) {
        if (db != null) return db.forUser(email);
        List<Order> list = new ArrayList<>(byUser.getOrDefault(email, List.of()));
        Collections.reverse(list);
        return list;
    }

    public synchronized Order place(String email, Map<Integer, Integer> cart,
                                    String name, String address, String city, String zip) {
        if (cart.isEmpty()) throw new IllegalArgumentException("your cart is empty");
        List<Line> lines = new ArrayList<>();
        int subtotal = 0;
        for (var e : cart.entrySet()) {
            Product p = catalog.find(e.getKey())
                .orElseThrow(() -> new IllegalArgumentException("unknown product " + e.getKey()));
            if (e.getValue() > p.stock()) {
                throw new IllegalArgumentException("only " + p.stock() + " left of " + p.name());
            }
            lines.add(new Line(p.id(), p.name(), p.priceCents(), e.getValue()));
            subtotal += p.priceCents() * e.getValue();
        }
        int number = db != null ? db.nextNumber() : next.getAndIncrement();
        Order o = new Order("CC-" + number, Instant.now().toString(), name, address, city, zip,
            lines, subtotal, Pricing.shipping(subtotal), Pricing.tax(subtotal), Pricing.total(subtotal));
        if (db != null) db.save(email, o); // before taking stock: if the database is down, nothing changes
        for (Line l : lines) catalog.find(l.productId()).get().takeStock(l.quantity());
        if (db == null) byUser.computeIfAbsent(email, k -> new CopyOnWriteArrayList<>()).add(o);
        return o;
    }
}
