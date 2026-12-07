import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import App from './App';

describe('App', () => {
  it('affiche le titre et le message de bienvenue', () => {
    render(<App />);

    expect(
      screen.getByRole('heading', {
        level: 1,
        name: 'IdeaBoard',
      }),
    ).toBeDefined();

    expect(screen.getByText('Bienvenue sur la plateforme IdeaBoard.')).toBeDefined();
  });
});
