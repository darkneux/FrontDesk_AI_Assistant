"use client"

import { usePathname } from "next/navigation"
import { AppLayout } from "./app-layout"

interface ConditionalLayoutProps {
  children: React.ReactNode
}

export function ConditionalLayout({ children }: ConditionalLayoutProps) {
  const pathname = usePathname()

  // Pages that should not have the app layout (login, signup, etc.)
  const authPages = ["/login", "/signup", "/forgot-password"]

  if (authPages.includes(pathname)) {
    return <>{children}</>
  }

  return <AppLayout>{children}</AppLayout>
}
