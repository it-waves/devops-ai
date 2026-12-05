variable "name" {
type = string
  default   =   "cloudcart"
}
resource "terraform_data" "x" { input = var.nme }
