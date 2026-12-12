export function getQueryParams(): any {
  const searchParams = new URLSearchParams(window.location.search);
  const result = new Map<string, string | string[]>();
  for (const [key, value] of searchParams) {
    const previous = result.get(key);
    if (Array.isArray(previous)) {
      previous.push(value);
    } else if (previous !== undefined) {
      result.set(key, [previous, value]);
    } else {
      result.set(key, value);
    }
  }

  return Object.fromEntries(result);
}
