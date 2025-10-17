# Chef recipe for installing a package
#
# This recipe installs the curl package

package 'curl' do
  action :install
end

# Example of installing multiple packages
%w[wget git vim].each do |pkg|
  package pkg do
    action :install
  end
end