'use client'

import { useEffect, useMemo, useState } from 'react'
import { useRouter } from 'next/navigation'
import { ArrowLeftOnRectangleIcon } from '@heroicons/react/24/outline'
import { CsvImportForm } from '@/components/csv-import-form'
import { ManualOrderForm } from '@/components/manual-order-form'
import { OrdersFilters } from '@/components/orders-filters'
import { OrdersTable } from '@/components/orders-table'
import { Pagination } from '@/components/pagination'
import { listOrdersRequest } from '@/lib/api'
import { clearToken, getToken } from '@/lib/auth'
import type { OrderFilters, OrdersResponse } from '@/lib/types'

const EMPTY_META: OrdersResponse['meta'] = {
	page: 1,
	limit: 10,
	total: 0,
	totalPages: 1,
}

function toIso(value?: string) {
	if (!value) return undefined
	const parsed = new Date(value)
	return Number.isNaN(parsed.getTime()) ? undefined : parsed.toISOString()
}

export default function DashboardPage() {
	const router = useRouter()
	const [token, setTokenState] = useState<string | null>(null)
	const [loading, setLoading] = useState(true)
	const [error, setError] = useState<string | null>(null)
	const [filters, setFilters] = useState<OrderFilters>({})
	const [page, setPage] = useState(1)
	const [reloadKey, setReloadKey] = useState(0)
	const [data, setData] = useState<OrdersResponse>({
		data: [],
		meta: EMPTY_META,
	})

	useEffect(() => {
		const stored = getToken()
		if (!stored) {
			router.replace('/login')
			return
		}
		setTokenState(stored)
	}, [router])

	const queryParams = useMemo(
		() => ({
			page,
			limit: 10,
			county: filters.county || undefined,
			city: filters.city || undefined,
			from: toIso(filters.from),
			to: toIso(filters.to),
			minTaxRate: filters.minTaxRatePct
				? Number(filters.minTaxRatePct) / 100
				: undefined,
			maxTaxRate: filters.maxTaxRatePct
				? Number(filters.maxTaxRatePct) / 100
				: undefined,
		}),
		[filters, page],
	)

	useEffect(() => {
		const authToken = token
		if (!authToken) return
		let ignore = false

		async function load() {
			setLoading(true)
			setError(null)
			try {
				const response = await listOrdersRequest(queryParams, authToken!)
				if (!ignore) setData(response)
			} catch (loadError) {
				if (!ignore) {
					setError(
						loadError instanceof Error
							? loadError.message
							: 'Failed to load orders',
					)
				}
			} finally {
				if (!ignore) setLoading(false)
			}
		}

		void load()
		return () => {
			ignore = true
		}
	}, [queryParams, token, reloadKey])

	if (!token) return <main className='min-h-screen bg-slate-100' />

	return (
		<main className='min-h-screen bg-[linear-gradient(180deg,#f8fafc_0%,#eef2ff_45%,#f8fafc_100%)]'>
			<div className='mx-auto max-w-7xl px-4 py-8'>
				<header className='mb-6 flex flex-wrap items-center justify-between gap-4'>
					<div>
						<p className='text-xs font-semibold uppercase tracking-[0.2em] text-slate-500'>
							BetterMe NY Tax Admin
						</p>
						<h1 className='text-2xl font-semibold text-slate-900'>
							Orders Dashboard
						</h1>
						<p className='text-sm text-slate-600'>
							Import CSV, create manual orders, inspect composite tax
							breakdowns.
						</p>
					</div>
					<button
						type='button'
						onClick={() => {
							clearToken()
							router.replace('/login')
						}}
						className='inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-white px-4 py-2 text-sm text-slate-700 hover:bg-slate-50 cursor-pointer'
					>
						<ArrowLeftOnRectangleIcon className='h-4 w-4' />
						Logout
					</button>
				</header>

				<div className='mb-6 grid gap-4 lg:grid-cols-[0.95fr_1.4fr]'>
					<CsvImportForm
						token={token}
						onSuccess={() => setReloadKey(value => value + 1)}
					/>
					<ManualOrderForm
						token={token}
						onSuccess={() => setReloadKey(value => value + 1)}
					/>
				</div>

				<div className='mb-4'>
					<OrdersFilters
						values={filters}
						onApply={next => {
							setPage(1)
							setFilters(next)
						}}
						onReset={() => {
							setPage(1)
							setFilters({})
						}}
					/>
				</div>

				{error && (
					<div className='mb-4 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700'>
						{error}
					</div>
				)}

				<div className='mb-4 rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-600 shadow-sm'>
					Loaded {data.data.length} rows, total {data.meta.total} records
				</div>

				<div className='space-y-4'>
					<OrdersTable orders={data.data} loading={loading} />
					<Pagination
						page={data.meta.page}
						totalPages={Math.max(1, data.meta.totalPages)}
						onChange={setPage}
					/>
				</div>
			</div>
			<footer className='mt-auto p-4 text-center text-sm text-slate-500'>
				Developed by K team
			</footer>
		</main>
	)
}
