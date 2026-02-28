'use client'

import { useState } from 'react'
import { useForm } from 'react-hook-form'
import { useRouter } from 'next/navigation'
import { LockClosedIcon } from '@heroicons/react/24/outline'
import { loginRequest } from '@/lib/api'
import { setToken } from '@/lib/auth'

type FormValues = {
	email: string
	password: string
}

export function LoginForm() {
	const router = useRouter()
	const [error, setError] = useState<string | null>(null)
	const [loading, setLoading] = useState(false)
	const {
		register,
		handleSubmit,
		formState: { errors },
	} = useForm<FormValues>({
		defaultValues: {
			email: 'admin@example.com',
			password: 'password',
		},
	})

	const onSubmit = handleSubmit(async values => {
		setLoading(true)
		setError(null)
		try {
			const result = await loginRequest(values.email, values.password)
			setToken(result.accessToken)
			router.push('/dashboard')
		} catch (submitError) {
			setError(
				submitError instanceof Error ? submitError.message : 'Login failed',
			)
		} finally {
			setLoading(false)
		}
	})

	return (
		<form
			onSubmit={onSubmit}
			className='space-y-4 rounded-2xl border border-white/20 bg-white p-6 shadow-lg'
		>
			<div className='flex items-center gap-2'>
				<LockClosedIcon className='h-5 w-5 text-slate-700' />
				<h1 className='text-lg font-semibold text-slate-900'>Admin Login</h1>
			</div>

			<label className='block'>
				<span className='mb-1 block text-sm text-slate-700'>Email</span>
				<input
					type='email'
					className='w-full rounded-xl border border-slate-300 px-3 py-2'
					{...register('email', { required: 'Email is required' })}
				/>
				{errors.email && (
					<p className='mt-1 text-xs text-red-700'>{errors.email.message}</p>
				)}
			</label>

			<label className='block'>
				<span className='mb-1 block text-sm text-slate-700'>Password</span>
				<input
					type='password'
					className='w-full rounded-xl border border-slate-300 px-3 py-2'
					{...register('password', { required: 'Password is required' })}
				/>
				{errors.password && (
					<p className='mt-1 text-xs text-red-700'>{errors.password.message}</p>
				)}
			</label>

			{error && (
				<p className='rounded-xl bg-red-50 px-3 py-2 text-sm text-red-700'>
					{error}
				</p>
			)}

			<button
				type='submit'
				disabled={loading}
				className='w-full cursor-pointer rounded-xl bg-slate-900 px-4 py-2 text-sm font-medium text-white hover:bg-slate-700 disabled:opacity-60'
			>
				{loading ? 'Signing in...' : 'Sign in'}
			</button>
		</form>
	)
}
