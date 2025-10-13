# A sample Puppet class for network configuration
class PuppetNetworkConfig {
  # Define network interfaces and their settings
  # This is a basic example and might require specific modules like 'puppetlabs-network'
  # for full functionality in a real Puppet environment.

  # Example: Configure an ethernet interface
  network::interface { 'eth0':
    ipaddress => '192.168.1.10',
    netmask   => '255.255.255.0',
    gateway   => '192.168.1.1',
    onboot    => true,
  }

  # Example: Configure DNS settings
  file { '/etc/resolv.conf':
    ensure  => file,
    content => "nameserver 8.8.8.8\nnameserver 8.8.4.4\n",
    mode    => '0644',
    owner   => 'root',
    group   => 'root',
  }
}