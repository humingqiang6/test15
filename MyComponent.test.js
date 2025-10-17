import React from 'react';
import { render, screen } from '@testing-library/react';
import '@testing-library/jest-dom';
import MyComponent from './MyComponent';

describe('MyComponent', () => {
  test('renders title and children correctly', () => {
    const title = 'Test Title';
    const children = 'Test Children';

    render(<MyComponent title={title}>{children}</MyComponent>);

    expect(screen.getByText(title)).toBeInTheDocument();
    expect(screen.getByText(children)).toBeInTheDocument();
  });

  test('renders different content when props change', () => {
    const { rerender } = render(<MyComponent title="First Title">First Children</MyComponent>);

    expect(screen.getByText('First Title')).toBeInTheDocument();
    expect(screen.getByText('First Children')).toBeInTheDocument();

    rerender(<MyComponent title="Second Title">Second Children</MyComponent>);

    expect(screen.getByText('Second Title')).toBeInTheDocument();
    expect(screen.getByText('Second Children')).toBeInTheDocument();
  });
});