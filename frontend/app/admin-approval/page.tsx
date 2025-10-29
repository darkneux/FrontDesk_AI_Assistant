"use client"

import { useState, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Users, Mail, Calendar, CheckCircle, XCircle } from "lucide-react"
import { fetchPendingUsers, approveUser } from "@/lib/api"
import { useAuth } from "@/lib/auth-context"
import { AuthGuard } from "@/components/auth-guard"

interface PendingUser {
  id: string
  email: string
  name: string
  role: string
  is_active: boolean
  is_approved: boolean
  last_login: string | null
  created_at: string
}

export default function AdminApprovalPage() {
  const { user } = useAuth()
  const [pendingUsers, setPendingUsers] = useState<PendingUser[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState("")

  useEffect(() => {
    if (user?.role === "admin") {
      loadPendingUsers()
    }
  }, [user])

  const loadPendingUsers = async () => {
    try {
      setLoading(true)
      const users = await fetchPendingUsers()
      setPendingUsers(users)
    } catch (err: any) {
      setError(err.message || "Failed to load pending users")
    } finally {
      setLoading(false)
    }
  }

  const handleApprove = async (userId: string) => {
    try {
      await approveUser(userId)
      // Reload the list
      await loadPendingUsers()
    } catch (err: any) {
      setError(err.message || "Failed to approve user")
    }
  }

  if (user?.role !== "admin") {
    return (
      <div className="p-8">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-red-500">Access Denied</h1>
          <p className="text-muted-foreground">You don't have permission to access this page.</p>
        </div>
      </div>
    )
  }

  return (
    <AuthGuard>
      <div className="p-8 space-y-8">
        <div className="space-y-6">
          <div className="flex items-center justify-between">
            <Button onClick={loadPendingUsers} disabled={loading}>
              {loading ? "Loading..." : "Refresh"}
            </Button>
          </div>

          {error && (
            <div className="p-4 bg-red-500/10 border border-red-500/20 rounded-lg text-red-500">
              {error}
            </div>
          )}

          {loading ? (
            <div className="text-center py-8">
              <div className="w-8 h-8 border-2 border-primary border-t-transparent rounded-full animate-spin mx-auto"></div>
              <p className="mt-2 text-muted-foreground">Loading pending users...</p>
            </div>
          ) : pendingUsers.length === 0 ? (
            <Card className="p-8 text-center">
              <Users className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
              <h3 className="text-xl font-semibold mb-2">No Pending Users</h3>
              <p className="text-muted-foreground">All users have been approved.</p>
            </Card>
          ) : (
            <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
              {pendingUsers.map((pendingUser) => (
                <Card key={pendingUser.id} className="p-6">
                  <div className="space-y-4">
                    <div className="flex items-start justify-between">
                      <div className="flex items-center gap-3">
                        <div className="w-12 h-12 rounded-full bg-gradient-to-br from-primary to-accent flex items-center justify-center">
                          <Users className="w-6 h-6 text-white" />
                        </div>
                        <div>
                          <h3 className="font-semibold">{pendingUser.name}</h3>
                          <p className="text-sm text-muted-foreground">{pendingUser.role}</p>
                        </div>
                      </div>
                      <Badge className="bg-yellow-500/10 text-yellow-500">
                        Pending
                      </Badge>
                    </div>

                    <div className="space-y-2 text-sm">
                      <div className="flex items-center gap-2 text-muted-foreground">
                        <Mail className="w-4 h-4" />
                        <span>{pendingUser.email}</span>
                      </div>
                      <div className="flex items-center gap-2 text-muted-foreground">
                        <Calendar className="w-4 h-4" />
                        <span>Joined {new Date(pendingUser.created_at).toLocaleDateString()}</span>
                      </div>
                    </div>

                    <div className="pt-4 border-t">
                      <Button
                        onClick={() => handleApprove(pendingUser.id)}
                        className="w-full bg-green-500 hover:bg-green-600 text-white"
                      >
                        <CheckCircle className="w-4 h-4 mr-2" />
                        Approve User
                      </Button>
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          )}
        </div>
      </div>
    </AuthGuard>
  )
}