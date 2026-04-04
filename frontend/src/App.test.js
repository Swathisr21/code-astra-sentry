import { render, screen } from '@testing-library/react';
import App from './App';

test('renders Code Astra Sentry header', () => {
  render(<App />);
  const headerElement = screen.getByText(/Code Astra Sentry/i);
  expect(headerElement).toBeInTheDocument();
});

test('renders welcome message', () => {
  render(<App />);
  const welcomeElement = screen.getByText(/How can I help you/i);
  expect(welcomeElement).toBeInTheDocument();
});

test('renders input area', () => {
  render(<App />);
  const inputElement = screen.getByPlaceholderText(/Message Code Astra/i);
  expect(inputElement).toBeInTheDocument();
});