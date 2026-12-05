variable "shop_name" {
  type = string
}

resource "random_pet" "suffix" {
  length = 2
}

resource "local_file" "welcome" {
  filename = "${path.root}/${var.shop_name}-${random_pet.suffix.id}.txt"
  content  = "Welcome to ${var.shop_name}"
}

output "file_name" {
  value = local_file.welcome.filename
}
