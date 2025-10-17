# Chef recipe to install a package

# Example recipe to install the 'curl' package
package 'curl' do
  action :install
end

# You can replace 'curl' with any package name you need to install
# This recipe can be used in a Chef cookbook
