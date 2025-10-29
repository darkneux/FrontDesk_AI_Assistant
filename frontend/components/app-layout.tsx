"use client"

import { Sidebar } from "./sidebar"
import { TopNav } from "./top-nav"
import { TimeTrackerWidget } from "./time-tracker-widget"
import { AuthGuard } from "./auth-guard"

interface AppLayoutProps {
  children: React.ReactNode
}

export function AppLayout({ children }: AppLayoutProps) {
  return (
    <AuthGuard>
      <div className="flex h-screen bg-background">
        {/* Sidebar */}
        <Sidebar />

        {/* Main Content */}
        <div className="flex-1 flex flex-col overflow-hidden">
          {/* Top Navigation */}
          <TopNav />

          {/* Page Content */}
          <main className="flex-1 overflow-auto bg-background">
            {children}
          </main>

          {/* Time Tracker Widget */}
          {/* <TimeTrackerWidget /> */}
        </div>
      </div>
    </AuthGuard>
  )
}
