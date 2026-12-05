terraform {
  required_providers {
    local  = { source = "hashicorp/local" }
    random = { source = "hashicorp/random" }
  }
}

variable "shop_name" {
  type    = string
  default = "cloudcart"
}

locals {
  greeting = "Welcome to ${var.shop_name}"
}

resource "random_pet" "suffix" {
  length = 2
}

resource "local_file" "welcome" {
  filename = "${path.module}/${var.shop_name}-${random_pet.suffix.id}.txt"
  content  = local.greeting
}

output "welcome_file" {
  value = local_file.welcome.filename
}
