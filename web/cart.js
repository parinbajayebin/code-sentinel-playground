/**
 * Compute the total price for a list of line items.
 * @param {Array<{ price: number, qty: number }>} items Cart line items.
 * @returns {number} Sum of item subtotals.
 */
export function calculateTotal(items) {
  let total = 0;
  for (const item of items) {
    total += item.price * item.qty;
  }
  return total;
}
