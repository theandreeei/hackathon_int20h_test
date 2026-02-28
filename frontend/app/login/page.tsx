import { LoginForm } from '@/components/login-form'

export default function LoginPage() {
	return (
		<main className='grid min-h-screen place-items-center bg-[radial-gradient(circle_at_20%_10%,#fef3c7,transparent_42%),radial-gradient(circle_at_80%_15%,#bfdbfe,transparent_40%),linear-gradient(180deg,#f8fafc,#e2e8f0)] p-4'>
			<div className='w-full max-w-md'>
				<LoginForm />
			</div>
			<footer className='mt-auto p-4 text-center text-sm text-slate-500'>
				Developed by K team
			</footer>
		</main>
	)
}
