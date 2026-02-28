type Props = {
	page: number
	totalPages: number
	onChange: (nextPage: number) => void
}

export function Pagination({ page, totalPages, onChange }: Props) {
	return (
		<div className='flex items-center justify-between rounded-2xl border border-slate-200 bg-white px-4 py-3 shadow-sm'>
			<div className='text-sm text-slate-600'>
				Page {page} of {totalPages}
			</div>
			<div className='flex gap-2'>
				<button
					type='button'
					disabled={page <= 1}
					onClick={() => onChange(page - 1)}
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm disabled:opacity-40 cursor-pointer'
				>
					Previous
				</button>
				<button
					type='button'
					disabled={page >= totalPages}
					onClick={() => onChange(page + 1)}
					className='rounded-xl border border-slate-300 px-3 py-2 text-sm disabled:opacity-40 cursor-pointer'
				>
					Next
				</button>
			</div>
		</div>
	)
}
