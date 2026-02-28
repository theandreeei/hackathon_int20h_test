export type Order = {
  id: string;
  latitude: number;
  longitude: number;
  subtotal: number;
  compositeTaxRate: number;
  taxAmount: number;
  totalAmount: number;
  stateRate: number;
  countyRate: number;
  cityRate: number;
  specialRates: number;
  state: string;
  county: string;
  city: string;
  jurisdictions?: Record<string, unknown> | null;
  timestamp: string;
  createdAt: string;
};

export type OrdersResponse = {
  data: Order[];
  meta: {
    page: number;
    limit: number;
    total: number;
    totalPages: number;
  };
};

export type OrderFilters = {
  county?: string;
  city?: string;
  from?: string;
  to?: string;
  minTaxRatePct?: string;
  maxTaxRatePct?: string;
};
