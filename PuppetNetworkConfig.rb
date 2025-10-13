# A sample Puppet class for network configuration.
# This class is saved in a file named PuppetNetworkConfig.rb.

class PuppetNetworkConfig {
  # Constructor to initialize the network configuration object
  # @param interface [String] The network interface name (e.g., 'eth0', 'ens3')
  # @param ip_address [String] The desired static IP address (e.g., '192.168.1.10')
  # @param netmask [String] The subnet mask (e.g., '255.255.255.0')
  # @param gateway [String] The default gateway (e.g., '192.168.1.1')
  # @param dns_servers [Array<String>] An array of DNS server addresses
  def initialize(interface, ip_address, netmask, gateway, dns_servers)
    @interface = interface
    @ip_address = ip_address
    @netmask = netmask
    @gateway = gateway
    @dns_servers = dns_servers
  end

  # Generates a string representation of the network configuration
  # This simulates the configuration that Puppet might apply.
  # @return [String] A formatted string describing the configuration.
  def to_s
    config = "Puppet Network Configuration:\n"
    config += "  Interface: #{@interface}\n"
    config += "  IP Address: #{@ip_address}\n"
    config += "  Netmask: #{@netmask}\n"
    config += "  Gateway: #{@gateway}\n"
    config += "  DNS Servers: #{@dns_servers.join(', ')}\n"
    config
  end

  # Simulates the Puppet resource definitions for network settings
  # In a real Puppet manifest, this would use native resource types.
  # @return [String] A string representing the Puppet resource code.
  def generate_puppet_resources
    resources = "# Generated Puppet Resources for Network Configuration\n"
    resources += "file { '/etc/network/interfaces.d/config_#{@interface}':\n"
    resources += "  ensure  => file,\n"
    resources += "  content => \"iface #{@interface} inet static\\n\"\n"
    resources += "           \"address #{@ip_address}\\n\"\n"
    resources += "           \"netmask #{@netmask}\\n\"\n"
    resources += "           \"gateway #{@gateway}\\n\",\n"
    resources += "}\n\n"

    # Example for managing DNS via resolv.conf
    dns_content = @dns_servers.map { |server| "nameserver #{server}" }.join("\n")
    resources += "file { '/etc/resolv.conf':\n"
    resources += "  ensure  => file,\n"
    resources += "  content => \"#{dns_content}\\n\",\n"
    resources += "}\n"

    resources
  end
}

# Example usage:
# config = PuppetNetworkConfig.new('ens3', '192.168.1.100', '255.255.255.0', '192.168.1.1', ['8.8.8.8', '1.1.1.1'])
# puts config.to_s
# puts config.generate_puppet_resources
