import { render, screen } from '@testing-library/react';
import '@testing-library/jest-dom';

// Mock next/navigation
jest.mock('next/navigation', () => ({
  useRouter: () => ({ push: jest.fn(), replace: jest.fn() }),
  usePathname: () => '/',
  useParams: () => ({ id: 'test-id' }),
}));

// Simple unit tests for utility functions
import { cn, formatDate, getErrorMessage, PROJECT_STATUS_LABELS } from '../lib/utils';

describe('Utils', () => {
  test('cn merges class names correctly', () => {
    expect(cn('foo', 'bar')).toBe('foo bar');
    expect(cn('foo', undefined, 'bar')).toBe('foo bar');
    expect(cn('text-sm', 'text-lg')).toBe('text-lg'); // tailwind-merge deduplication
  });

  test('PROJECT_STATUS_LABELS has all statuses', () => {
    expect(PROJECT_STATUS_LABELS.draft).toBe('Draft');
    expect(PROJECT_STATUS_LABELS.complete).toBe('Complete');
    expect(PROJECT_STATUS_LABELS.generating).toBe('Generating...');
  });

  test('getErrorMessage extracts message from error', () => {
    const axiosErr = { response: { data: { detail: 'Not found' } } };
    expect(getErrorMessage(axiosErr)).toBe('Not found');
    expect(getErrorMessage(new Error('Test error'))).toBe('Test error');
    expect(getErrorMessage('unknown')).toBe('An unexpected error occurred');
  });
});

describe('StatusBadge', () => {
  test('renders without crashing', () => {
    // Basic smoke test
    const { ProjectStatusBadge } = require('../components/ui/StatusBadge');
    render(<ProjectStatusBadge status="draft" />);
    expect(screen.getByText('Draft')).toBeInTheDocument();
  });

  test('renders complete status', () => {
    const { ProjectStatusBadge } = require('../components/ui/StatusBadge');
    render(<ProjectStatusBadge status="complete" />);
    expect(screen.getByText('Complete')).toBeInTheDocument();
  });
});
