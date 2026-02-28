import type { Order } from '@/lib/types'

type Props = {
	orders: Order[]
	loading: boolean
}

function money(value: number) {
	return new Intl.NumberFormat('en-US', {
		style: 'currency',
		currency: 'USD',
	}).format(value)
}

function pct(value: number) {
	return `${(value * 100).toFixed(3)}%`
}

export function OrdersTable({ orders, loading }: Props) {
	return (
		<div className='overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-sm'>
			<div className='overflow-x-auto'>
				<table className='min-w-full text-left text-sm'>
					<thead className='bg-slate-50 text-slate-700'>
						<tr>
							<th className='px-4 py-3 font-medium'>Timestamp</th>
							<th className='px-4 py-3 font-medium'>County / City</th>
							<th className='px-4 py-3 font-medium'>Subtotal</th>
							<th className='px-4 py-3 font-medium'>Tax Rate</th>
							<th className='px-4 py-3 font-medium'>Tax Amount</th>
							<th className='px-4 py-3 font-medium'>Total</th>
							<th className='px-4 py-3 font-medium'>Breakdown</th>
						</tr>
					</thead>
					<tbody>
						{loading ? (
							<tr>
								<td
									colSpan={7}
									className='px-4 py-8 text-center text-slate-500'
								>
									Loading...
								</td>
							</tr>
						) : orders.length === 0 ? (
							<tr>
								<td
									colSpan={7}
									className='px-4 py-8 text-center text-slate-500'
								>
									No orders found
								</td>
							</tr>
						) : (
							orders.map(order => (
								<tr
									key={order.id}
									className='border-t border-slate-100 align-top'
								>
									<td className='px-4 py-3 whitespace-nowrap text-slate-700'>
										{new Date(order.timestamp).toLocaleString()}
									</td>
									<td className='px-4 py-3'>
										<div className='font-medium text-slate-900'>
											{order.county}
										</div>
										<div className='text-xs text-slate-500'>{order.city}</div>
									</td>
									<td className='px-4 py-3'>{money(order.subtotal)}</td>
									<td className='px-4 py-3'>{pct(order.compositeTaxRate)}</td>
									<td className='px-4 py-3'>{money(order.taxAmount)}</td>
									<td className='px-4 py-3'>{money(order.totalAmount)}</td>
									<td className='px-4 py-3 text-xs text-slate-700'>
										<div>state: {pct(order.stateRate)}</div>
										<div>county: {pct(order.countyRate)}</div>
										<div>city: {pct(order.cityRate)}</div>
										<div>special: {pct(order.specialRates)}</div>
									</td>
								</tr>
							))
						)}
					</tbody>
				</table>
			</div>
		</div>
	)
}
