terraform {
  required_providers { local = { source = "hashicorp/local" } }
}
variable "env" { type = string }
variable "replicas" { type = number }
resource "local_file" "config" {
  filename = "${path.module}/app-${var.env}.conf"
  content  = "env=${var.env}\nreplicas=${var.replicas}\n"
}
