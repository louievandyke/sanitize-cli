# Consul server agent config (all secrets below are FAKE).
datacenter = "dc1"
node_name  = "consul-server-01.prod.acme.internal"
data_dir   = "/opt/consul/data"

server           = true
bootstrap_expect = 3
retry_join       = ["10.42.1.10", "10.42.1.11", "10.42.1.12"]

# Serf gossip encryption key.
encrypt = "cg8e6FzA0bT0Yx1pXmQ2Rk7vNw9sLd3JhUe5oCfBaI="

acl {
  enabled        = true
  default_policy = "deny"
  down_policy    = "extend-cache"

  tokens {
    agent   = "b7c9e1d2-aaaa-bbbb-cccc-1234567890ab"
    default = "4e1f2a3b-0000-1111-2222-333344445555"
  }
}

tls {
  defaults {
    ca_file   = "/etc/consul.d/ca.pem"
    cert_file = "/etc/consul.d/cert.pem"
    key_file  = "/etc/consul.d/key.pem"
    verify_incoming = true
  }
}

# Ops contact: ops@acme.example.com
