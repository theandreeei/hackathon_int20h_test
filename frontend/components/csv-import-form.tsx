'use client'

import { useState } from 'react'
import { ArrowUpTrayIcon } from '@heroicons/react/24/outline'
import { importCsvRequest } from '@/lib/api'

type Props = {
	token: string
	onSuccess: () => void
}

export function CsvImportForm({ token, onSuccess }: Props) {
	const [file, setFile] = useState<File | null>(null)
	const [loading, setLoading] = useState(false)
	const [message, setMessage] = useState<string | null>(null)
	const [error, setError] = useState<string | null>(null)

	async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
		event.preventDefault()
		if (!file) {
			setError('Choose a CSV file first.')
			return
		}

		setLoading(true)
		setError(null)
		setMessage(null)
		try {
			const result = await importCsvRequest(file, token)
			setMessage(`Imported ${result.processed} orders`)
			onSuccess()
		} catch (submitError) {
			setError(
				submitError instanceof Error ? submitError.message : 'Import failed',
			)
		} finally {
			setLoading(false)
		}
	}

	return (
		<form
			onSubmit={onSubmit}
			className='rounded-2xl border border-slate-200 bg-white p-4 shadow-sm'
		>
			<div className='mb-3 flex items-center gap-2'>
				<ArrowUpTrayIcon className='h-5 w-5 text-slate-700' />
				<h2 className='text-sm font-semibold text-slate-900'>CSV Import</h2>
			</div>
			<input
				type='file'
				accept='.csv,text/csv'
				onChange={event => setFile(event.target.files?.[0] ?? null)}
				className='w-full rounded-xl border border-slate-300 px-3 py-2 text-sm cursor-pointer'
			/>
			<button
				type='submit'
				disabled={loading}
				className='mt-3 w-full rounded-xl bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-500 disabled:opacity-60 cursor-pointer'
			>
				{loading ? 'Importing...' : 'Upload & Import'}
			</button>
			{message && <p className='mt-2 text-xs text-emerald-700'>{message}</p>}
			{error && <p className='mt-2 text-xs text-red-700'>{error}</p>}
		</form>
	)
}
