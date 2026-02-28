import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
	title: 'Tax Admin (Your ad can be here)',
	description: 'Admin panel for NY tax calculations',
}

export default function RootLayout({
	children,
}: Readonly<{
	children: React.ReactNode
}>) {
	return (
		<html lang='en'>
			<body>{children}</body>
		</html>
	)
}
