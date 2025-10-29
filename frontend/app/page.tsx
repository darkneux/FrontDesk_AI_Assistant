"use client"

import { KPICards } from "@/components/kpi-cards"
import { HelpRequestsChart } from "@/components/help-requests-chart"
import { RemindersWidget } from "@/components/reminders-widget"
import SupervisorTable from "@/components/supervisor-table"
import { KBGrowthChart } from "@/components/kb-growth-chart"
import { ResolutionTimeWidget } from "@/components/resolution-time-widget"

export default function Home() {
  return (
    <div className="p-8 space-y-8">
      {/* KPI Cards */}
      <KPICards />

      {/* Help Requests Chart */}
      <HelpRequestsChart />

      {/* Reminders Widget */}
      <RemindersWidget />

      {/* Two Column Layout for Charts */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        <KBGrowthChart />
        <ResolutionTimeWidget />
      </div>

      {/* Supervisor Table */}
      <SupervisorTable />
    </div>
  )
}
