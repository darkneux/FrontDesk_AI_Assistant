"use client"

import { Plus, Download } from "lucide-react"

interface DashboardHeaderProps {
  title?: string
  description?: string
  showActions?: boolean
}

export function DashboardHeader({ 
  title = "Dashboard", 
  description = "Monitor, manage, and optimize your salon AI assistant.",
  showActions = true 
}: DashboardHeaderProps) {
  return (
    <div className="flex items-start justify-between">
      <div>
        <h1 className="text-3xl font-bold text-foreground">{title}</h1>
        <p className="text-muted-foreground mt-2">{description}</p>
      </div>

      {/* Action Buttons */}
      {showActions && (
        <div className="flex gap-3">
          <button className="flex items-center gap-2 px-4 py-2 rounded-lg bg-primary text-primary-foreground hover:opacity-90 transition-opacity font-medium">
            <Plus className="w-5 h-5" />
            Add Entry
          </button>
          <button className="flex items-center gap-2 px-4 py-2 rounded-lg border border-border bg-card text-foreground hover:bg-muted transition-colors font-medium">
            <Download className="w-5 h-5" />
            Import Data
          </button>
        </div>
      )}
    </div>
  )
}
