import { getQueryParams } from './GrafanaPluginRootPage.helpers';

describe('getQueryParams', () => {
  const originalUrl = window.location.href;

  afterEach(() => {
    window.history.replaceState(null, '', originalUrl);
  });

  test('keeps query names separate from inherited properties', () => {
    window.history.replaceState(null, '', '?toString=label');
    expect(getQueryParams()).toEqual({ toString: 'label' });
  });

  test('decodes single values and keeps repeated values in order', () => {
    window.history.replaceState(null, '', '?team=on+call&tag=a&tag=b&tag=c&empty=&first=&first=x');
    expect(getQueryParams()).toEqual({ team: 'on call', tag: ['a', 'b', 'c'], empty: '', first: ['', 'x'] });
  });
});
