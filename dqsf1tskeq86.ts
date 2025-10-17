import { Component, Input } from '@angular/core';

interface User {
  id: number;
  name: string;
  email: string;
  phone: string;
  website: string;
  company: {
    name: string;
    catchPhrase: string;
    bs: string;
  };
  address: {
    street: string;
    suite: string;
    city: string;
    zipcode: string;
  };
}

@Component({
  selector: 'app-user-profile',
  template: `
    <div class="profile-container">
      <h2>User Profile</h2>
      <div *ngIf="user" class="profile-card">
        <h3>{{ user.name }}</h3>
        <p><strong>Email:</strong> {{ user.email }}</p>
        <p><strong>Phone:</strong> {{ user.phone }}</p>
        <p><strong>Website:</strong> {{ user.website }}</p>
        <div class="address-section">
          <h4>Address</h4>
          <p>{{ user.address.street }}, {{ user.address.suite }}</p>
          <p>{{ user.address.city }}, {{ user.address.zipcode }}</p>
        </div>
        <div class="company-section">
          <h4>Company</h4>
          <p>{{ user.company.name }}</p>
          <p><em>{{ user.company.catchPhrase }}</em></p>
        </div>
      </div>
      <div *ngIf="!user" class="no-user">
        <p>No user data available</p>
      </div>
    </div>
  `,
  styles: [`
    .profile-container {
      max-width: 600px;
      margin: 20px auto;
      padding: 20px;
      border: 1px solid #ddd;
      border-radius: 8px;
      font-family: Arial, sans-serif;
    }
    
    .profile-card h3 {
      color: #333;
      margin-bottom: 10px;
    }
    
    .profile-card p {
      margin: 8px 0;
      line-height: 1.5;
    }
    
    .address-section, .company-section {
      margin-top: 15px;
      padding-top: 10px;
      border-top: 1px solid #eee;
    }
    
    .no-user {
      text-align: center;
      color: #666;
      font-style: italic;
    }
  `]
})
export class UserProfileComponent {
  @Input() user: User | undefined;
}