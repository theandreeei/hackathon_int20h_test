'use client'

import { useEffect } from 'react'
import { useForm } from 'react-hook-form'
import { FunnelIcon } from '@heroicons/react/24/outline'
import type { OrderFilters } from '@/lib/types'

type Props = {
	values: OrderFilters
	onApply: (filters: OrderFilters) => void
	onReset: () => void
}

export function OrdersFilters({ values, onApply, onReset }: Props) {
	const { register, handleSubmit, reset } = useForm<OrderFilters>({
		defaultValues: values,
	})

	useEffect(() => {
		reset(values)
	}, [reset, values])

	return (
		<form
			onSubmit={handleSubmit(onApply)}
			className='rounded-2xl border border-slate-200 bg-white p-4 shadow-sm'
		>
			<div className='mb-3 flex items-center gap-2'>
				<FunnelIcon className='h-5 w-5 text-slate-700' />
				<h2 className='text-sm font-semibold text-slate-900'>Filters</h2>
			</div>
			<div className='grid gap-3 md:grid-cols-3'>
				<input
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
					placeholder='County'
					{...register('county')}
				/>
				<input
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
					placeholder='City'
					{...register('city')}
				/>
				<div className='grid grid-cols-2 gap-2'>
					<input
						type='number'
						step='0.001'
						className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
						placeholder='Min tax %'
						{...register('minTaxRatePct')}
					/>
					<input
						type='number'
						step='0.001'
						className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
						placeholder='Max tax %'
						{...register('maxTaxRatePct')}
					/>
				</div>
				<input
					type='datetime-local'
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
					{...register('from')}
				/>
				<input
					type='datetime-local'
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm'
					{...register('to')}
				/>
			</div>
			<div className='mt-3 flex gap-2'>
				<button
					type='submit'
					className='rounded-xl bg-slate-900 px-4 py-2 text-sm font-medium text-white hover:bg-slate-700 cursor-pointer'
				>
					Apply
				</button>
				<button
					type='button'
					onClick={() => {
						reset({})
						onReset()
					}}
					className='rounded-xl border border-slate-300 px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-50 cursor-pointer'
				>
					Reset
				</button>
			</div>
		</form>
	)
}
