'use client'

import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { PlusCircleIcon } from '@heroicons/react/24/outline'
import { createOrderRequest } from '@/lib/api'

type Props = {
	token: string
	onSuccess: () => void
}

type FormValues = {
	latitude: number
	longitude: number
	subtotal: number
	timestamp?: string
}

export function ManualOrderForm({ token, onSuccess }: Props) {
	const [loading, setLoading] = useState(false)
	const [error, setError] = useState<string | null>(null)
	const [message, setMessage] = useState<string | null>(null)
	const { register, handleSubmit, reset } = useForm<FormValues>({
		defaultValues: {
			latitude: 40.758,
			longitude: -73.9855,
			subtotal: 50,
		},
	})

	const onSubmit = handleSubmit(async values => {
		setLoading(true)
		setError(null)
		setMessage(null)
		try {
			await createOrderRequest(
				{
					latitude: Number(values.latitude),
					longitude: Number(values.longitude),
					subtotal: Number(values.subtotal),
					timestamp: values.timestamp
						? new Date(values.timestamp).toISOString()
						: undefined,
				},
				token,
			)
			setMessage('Order created')
			reset({
				latitude: values.latitude,
				longitude: values.longitude,
				subtotal: values.subtotal,
				timestamp: '',
			})
			onSuccess()
		} catch (submitError) {
			setError(
				submitError instanceof Error ? submitError.message : 'Create failed',
			)
		} finally {
			setLoading(false)
		}
	})

	return (
		<form
			onSubmit={onSubmit}
			className='rounded-2xl border border-slate-200 bg-white p-4 shadow-sm'
		>
			<div className='mb-3 flex items-center gap-2'>
				<PlusCircleIcon className='h-5 w-5 text-slate-700' />
				<h2 className='text-sm font-semibold text-slate-900'>Manual Create</h2>
			</div>
			<div className='grid gap-3 sm:grid-cols-2'>
				<label className='text-sm'>
					<span className='mb-1 block text-slate-700'>Latitude</span>
					<input
						type='number'
						step='any'
						className='w-full rounded-xl border border-slate-300 px-3 py-2'
						{...register('latitude', { required: true, valueAsNumber: true })}
					/>
				</label>
				<label className='text-sm'>
					<span className='mb-1 block text-slate-700'>Longitude</span>
					<input
						type='number'
						step='any'
						className='w-full rounded-xl border border-slate-300 px-3 py-2'
						{...register('longitude', { required: true, valueAsNumber: true })}
					/>
				</label>
				<label className='text-sm'>
					<span className='mb-1 block text-slate-700'>Subtotal</span>
					<input
						type='number'
						step='0.01'
						className='w-full rounded-xl border border-slate-300 px-3 py-2'
						{...register('subtotal', { required: true, valueAsNumber: true })}
					/>
				</label>
				<label className='text-sm'>
					<span className='mb-1 block text-slate-700'>
						Timestamp (optional)
					</span>
					<input
						type='datetime-local'
						className='w-full rounded-xl border border-slate-300 px-3 py-2'
						{...register('timestamp')}
					/>
				</label>
			</div>
			{message && <p className='mt-2 text-xs text-emerald-700'>{message}</p>}
			{error && <p className='mt-2 text-xs text-red-700'>{error}</p>}
			<button
				type='submit'
				disabled={loading}
				className='mt-3 w-full rounded-xl bg-slate-900 px-4 py-2 text-sm font-medium text-white hover:bg-slate-700 disabled:opacity-60 cursor-pointer'
			>
				{loading ? 'Creating...' : 'Create Order'}
			</button>
		</form>
	)
}
