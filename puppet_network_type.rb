# frozen_string_literal: true

Puppet::Type.newtype(:network_config) do
  desc 'Custom Puppet type for managing network configurations.'

  ensurable

  newparam(:name, namevar: true) do
    desc 'The name of the network interface.'
    validate do |value|
      raise ArgumentError, "Name must be a valid string, got #{value.class}" unless value.is_a?(String)
    end
  end

  newproperty(:ipaddress) do
    desc 'The IP address for the interface.'
    validate do |value|
      raise ArgumentError, "IP address must be a valid string, got #{value.class}" unless value.is_a?(String)
      # Basic IP address validation (can be improved)
      unless value.match?(/^\d{1,3}(\.\d{1,3}){3}$/)
        raise ArgumentError, "Invalid IP address format: #{value}"
      end
    end
  end

  newproperty(:netmask) do
    desc 'The netmask for the interface.'
    validate do |value|
      raise ArgumentError, "Netmask must be a valid string, got #{value.class}" unless value.is_a?(String)
      # Basic netmask validation (can be improved)
      unless value.match?(/^\d{1,3}(\.\d{1,3}){3}$/)
        raise ArgumentError, "Invalid netmask format: #{value}"
      end
    end
  end

  newproperty(:gateway) do
    desc 'The default gateway for the interface.'
    validate do |value|
      raise ArgumentError, "Gateway must be a valid string, got #{value.class}" unless value.is_a?(String)
      # Basic IP address validation (can be improved)
      unless value.match?(/^\d{1,3}(\.\d{1,3}){3}$/)
        raise ArgumentError, "Invalid gateway format: #{value}"
      end
    end
  end
end
