"use client"

import { useEffect } from "react"
import { useRouter } from "next/navigation"
import { useAuth } from "@/lib/auth-context"

interface AuthGuardProps {
  children: React.ReactNode
  requireAdmin?: boolean
}

export function AuthGuard({ children, requireAdmin = false }: AuthGuardProps) {
  const { user, loading } = useAuth()
  const router = useRouter()

  useEffect(() => {
    if (!loading) {
      // If no user, redirect to login
      if (!user) {
        router.push("/login")
        return
      }

      // If admin required but user is not admin, redirect to dashboard
      if (requireAdmin && user.role !== "admin") {
        router.push("/")
        return
      }
    }
  }, [user, loading, requireAdmin, router])

  // Show loading state while checking auth
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="w-8 h-8 border-2 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-muted-foreground">Loading...</p>
        </div>
      </div>
    )
  }

  // Don't render children if not authenticated (redirect will happen)
  if (!user) {
    return null
  }

  // Check admin requirement
  if (requireAdmin && user.role !== "admin") {
    return null
  }

  return <>{children}</>
}
