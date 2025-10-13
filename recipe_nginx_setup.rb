# Chef recipe to install nginx

package 'nginx' do
  action :install
  notifies :start, 'service[nginx]', :delayed
end

service 'nginx' do
  action :nothing
end