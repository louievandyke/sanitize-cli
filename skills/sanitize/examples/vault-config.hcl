storage "consul" {
  address = "127.0.0.1:8500"
  path    = "vault/"
}

listener "tcp" {
  address     = "10.42.1.20:8200"
  tls_disable = 0
}

vault {
  token = "hvs.CAESIJ1example0token0value0only0fake00000"
}

seal "awskms" {
  region     = "us-west-2"
  access_key = "AKIA1234567890ABCDEF"
  secret_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}

# Admin contact: ops@acme.example.com
