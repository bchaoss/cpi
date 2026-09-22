
export interface ProductPrice {
  date: string
  price: number
}

export interface Product {
  name: string
  prices: ProductPrice[]
}

export interface PriceData {
  products: Product[]
}

export const mockPrice: PriceData = {
  products: [
    {
      name: 'Product A',
      prices: [
        { date: '2025-01', price: 10.00 },
        { date: '2025-02', price: 10.10 },
        { date: '2025-03', price: 10.20 },
        { date: '2025-04', price: 10.30 },
        { date: '2025-05', price: 10.30 },
        { date: '2025-06', price: 10.40 },
        { date: '2025-07', price: 10.50 },
        { date: '2025-08', price: 10.60 },
        { date: '2025-09', price: 10.70 },
        { date: '2025-10', price: 10.80 },
        { date: '2025-11', price: 10.90 },
        { date: '2025-12', price: 11.00 },
        { date: '2026-01', price: 11.10 },
      ],
    },
    {
      name: 'Product B',
      prices: [
        { date: '2025-01', price: 20.00 },
        { date: '2025-02', price: 20.00 },
        { date: '2025-03', price: 20.20 },
        { date: '2025-04', price: 20.20 },
        { date: '2025-05', price: 20.40 },
        { date: '2025-06', price: 20.50 },
        { date: '2025-07', price: 20.50 },
        { date: '2025-08', price: 20.70 },
        { date: '2025-09', price: 20.80 },
        { date: '2025-10', price: 21.00 },
        { date: '2025-11', price: 21.00 },
        { date: '2025-12', price: 21.20 },
        { date: '2026-01', price: 21.30 },
      ],
    },
    {
      name: 'Product C',
      prices: [
        { date: '2025-01', price: 5.00 },
        { date: '2025-02', price: 5.10 },
        { date: '2025-03', price: 5.10 },
        { date: '2025-04', price: 5.00 },
        { date: '2025-05', price: 5.20 },
        { date: '2025-06', price: 5.20 },
        { date: '2025-07', price: 5.30 },
        { date: '2025-08', price: 5.30 },
        { date: '2025-09', price: 5.40 },
        { date: '2025-10', price: 5.40 },
        { date: '2025-11', price: 5.50 },
        { date: '2025-12', price: 5.50 },
        { date: '2026-01', price: 5.60 },
      ],
    },
  ],
}
