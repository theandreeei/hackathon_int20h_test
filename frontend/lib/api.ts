import axios from "axios";
import type { OrdersResponse } from "./types";

const baseURL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

function apiClient(token?: string) {
  return axios.create({
    baseURL,
    headers: token ? { Authorization: `Bearer ${token}` } : undefined,
  });
}

function extractErrorMessage(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const apiMessage = error.response?.data?.message;
    if (typeof apiMessage === "string") return apiMessage;
    return error.message;
  }
  return error instanceof Error ? error.message : "Unexpected error";
}

export async function loginRequest(email: string, password: string) {
  try {
    const { data } = await apiClient().post<{ accessToken: string }>("/auth/login", {
      email,
      password,
    });
    return data;
  } catch (error) {
    throw new Error(extractErrorMessage(error));
  }
}

export async function importCsvRequest(file: File, token: string) {
  try {
    const formData = new FormData();
    formData.append("file", file);
    const { data } = await apiClient(token).post<{ processed: number }>("/orders/import", formData);
    return data;
  } catch (error) {
    throw new Error(extractErrorMessage(error));
  }
}

export async function createOrderRequest(
  payload: { latitude: number; longitude: number; subtotal: number; timestamp?: string },
  token: string,
) {
  try {
    const { data } = await apiClient(token).post("/orders", payload);
    return data;
  } catch (error) {
    throw new Error(extractErrorMessage(error));
  }
}

export async function listOrdersRequest(
  params: {
    page: number;
    limit: number;
    county?: string;
    city?: string;
    from?: string;
    to?: string;
    minTaxRate?: number;
    maxTaxRate?: number;
  },
  token: string,
) {
  try {
    const { data } = await apiClient(token).get<OrdersResponse>("/orders", { params });
    return data;
  } catch (error) {
    throw new Error(extractErrorMessage(error));
  }
}
