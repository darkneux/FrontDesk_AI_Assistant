"use client"

import { useState, useEffect } from "react"
import { Search, Bell, Settings, ChevronDown } from "lucide-react"
import { Avatar, AvatarImage, AvatarFallback } from "@/components/ui/avatar"
import { usePathname } from "next/navigation"

export function TopNav() {
  const pathname = usePathname()
  const [userName, setUserName] = useState("Admin")
  const [userRole, setUserRole] = useState("Manager")
  
  useEffect(() => {
    if (typeof window !== "undefined") {
      const name = localStorage.getItem("user_name") || "Admin"
      const role = localStorage.getItem("user_role") || "Manager"
      setUserName(name)
      setUserRole(role === "admin" ? "Admin" : role === "supervisor" ? "Supervisor" : "Manager")
    }
  }, [])
  
  const getPageInfo = () => {
    switch (pathname) {
      case "/":
        return { title: "Dashboard", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/help-requests":
        return { title: "Help Requests", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/knowledge-base":
        return { title: "Knowledge Base", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/supervisors":
        return { title: "Supervisors", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/admin-approval":
        return { title: "User Approval", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/analytics":
        return { title: "Analytics", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      case "/settings":
        return { title: "Settings", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
      default:
        return { title: "Dashboard", subtitle: "Monitor, manage, and optimize your salon AI assistant." }
    }
  }

  const { title, subtitle } = getPageInfo()
  
  const getInitials = (name: string) => {
    const parts = name.split(" ")
    if (parts.length >= 2) {
      return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
    }
    return name.substring(0, 2).toUpperCase()
  }

  return (
    <header className="sticky top-0 z-50 bg-card border-b border-border">
      {/* Navigation Bar */}
      <div className="h-16 flex items-center px-8 gap-4 border-b border-border">
        {/* Search Bar */}
        <div className="flex-1 max-w-md">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
            <input
              type="text"
              placeholder="Search tasks..."
              className="w-full pl-10 pr-4 py-2 rounded-lg bg-input border border-border text-foreground placeholder:text-muted-foreground focus:outline-none focus:ring-2 focus:ring-ring"
            />
          </div>
        </div>

        {/* Right Actions */}
        <div className="flex items-center gap-4">
          {/* Notifications */}
          <button className="p-2 hover:bg-muted rounded-lg transition-colors">
            <Bell className="w-5 h-5 text-foreground" />
          </button>

          {/* Settings */}
          <button className="p-2 hover:bg-muted rounded-lg transition-colors">
            <Settings className="w-5 h-5 text-foreground" />
          </button>

          {/* Profile */}
          <div className="flex items-center gap-3 pl-4 border-l border-border">
            <div className="text-right">
              <p className="text-sm font-medium text-foreground">{userName}</p>
              <p className="text-xs text-muted-foreground">{userRole}</p>
            </div>
            <div className="relative">
              <Avatar className="w-10 h-10">
                <AvatarImage src={`https://api.dicebear.com/7.x/avataaars/svg?seed=${userName}`} />
                <AvatarFallback>{getInitials(userName)}</AvatarFallback>
              </Avatar>
              <button className="absolute -bottom-1 -right-1 p-1 bg-card border border-border rounded-full hover:bg-muted transition-colors">
                <ChevronDown className="w-3 h-3 text-foreground" />
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Page Header */}
      <div className="px-8 py-3">
        <h1 className="text-2xl font-bold text-foreground">{title}</h1>
        <p className="text-sm text-muted-foreground">{subtitle}</p>
      </div>
    </header>
  )
}
