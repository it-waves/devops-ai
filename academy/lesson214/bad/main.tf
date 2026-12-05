terraform {
  required_providers {
    local = { source = "hashicorp/local" }
  }
}

variable "shop_name" {
  type    = string
  default = "cloudcart"
}

resource "local_file" "welcome" {
  filename = "${path.module}/welcome.txt"
  content  = "Welcome to ${var.shop_nam}"
}
