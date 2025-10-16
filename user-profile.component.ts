import { Component, OnInit } from '@angular/core';

export interface User {
  id: number;
  name: string;
  email: string;
  username: string;
  phone: string;
  website: string;
  address?: {
    street: string;
    suite: string;
    city: string;
    zipcode: string;
  };
  company?: {
    name: string;
    catchPhrase: string;
    bs: string;
  };
}

@Component({
  selector: 'app-user-profile',
  template: `
    <div class="user-profile">
      <h2>User Profile</h2>
      <div *ngIf="user" class="profile-container">
        <div class="profile-header">
          <h3>{{ user.name }}</h3>
          <p class="username">@{{ user.username }}</p>
        </div>
        <div class="profile-details">
          <div class="detail-item">
            <label>Email:</label>
            <span>{{ user.email }}</span>
          </div>
          <div class="detail-item">
            <label>Phone:</label>
            <span>{{ user.phone }}</span>
          </div>
          <div class="detail-item">
            <label>Website:</label>
            <span>{{ user.website }}</span>
          </div>
          <div class="detail-item" *ngIf="user.address">
            <label>Address:</label>
            <span>{{ user.address.street }}, {{ user.address.city }} {{ user.address.zipcode }}</span>
          </div>
          <div class="detail-item" *ngIf="user.company">
            <label>Company:</label>
            <span>{{ user.company.name }}</span>
          </div>
        </div>
      </div>
      <div *ngIf="!user" class="no-user">
        <p>No user data available.</p>
      </div>
    </div>
  `,
  styles: [`
    .user-profile {
      max-width: 600px;
      margin: 20px auto;
      padding: 20px;
      border: 1px solid #ddd;
      border-radius: 8px;
      font-family: Arial, sans-serif;
    }
    
    .profile-container {
      margin-top: 15px;
    }
    
    .profile-header h3 {
      margin: 0 0 5px 0;
      color: #333;
    }
    
    .username {
      color: #666;
      font-style: italic;
      margin: 0 0 15px 0;
    }
    
    .profile-details {
      display: flex;
      flex-direction: column;
    }
    
    .detail-item {
      display: flex;
      margin-bottom: 10px;
      padding-bottom: 10px;
      border-bottom: 1px solid #eee;
    }
    
    .detail-item label {
      font-weight: bold;
      width: 100px;
      color: #555;
    }
    
    .detail-item span {
      flex: 1;
    }
    
    .no-user {
      text-align: center;
      padding: 20px;
      color: #999;
    }
  `]
})
export class UserProfileComponent implements OnInit {
  user: User | undefined;

  ngOnInit(): void {
    // In a real app, this would come from a service
    this.user = {
      id: 1,
      name: 'John Doe',
      email: 'john.doe@example.com',
      username: 'johndoe',
      phone: '1-234-567-8900',
      website: 'johndoe.example.com',
      address: {
        street: '123 Main St',
        suite: 'Apt 4B',
        city: 'New York',
        zipcode: '10001'
      },
      company: {
        name: 'Example Corp',
        catchPhrase: 'Innovative solutions',
        bs: 'synergize scalable web services'
      }
    };
  }
}