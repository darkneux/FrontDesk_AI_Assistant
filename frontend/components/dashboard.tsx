"use client"

import { Sidebar } from "./sidebar"
import { TopNav } from "./top-nav"
import { DashboardHeader } from "./dashboard-header"
import { KPICards } from "./kpi-cards"
import { HelpRequestsChart } from "./help-requests-chart"
import { RemindersWidget } from "./reminders-widget"
import { SupervisorTable } from "./supervisor-table"
import { KBGrowthChart } from "./kb-growth-chart"
import { SatisfactionWidget } from "./satisfaction-widget"

export function Dashboard() {
  return (
    <div className="flex h-screen bg-background">
      {/* Sidebar */}
      <Sidebar />

      {/* Main Content */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Top Navigation */}
        <TopNav />

        {/* Page Content */}
        <main className="flex-1 overflow-auto bg-background">
          <div className="p-8 space-y-8">
            {/* Dashboard Header */}
            <DashboardHeader />

            {/* KPI Cards */}
            <KPICards />

            {/* Help Requests Chart */}
            <HelpRequestsChart />

            {/* Reminders Widget */}
            <RemindersWidget />

            {/* Two Column Layout for Charts */}
            <div className="grid grid-cols-2 gap-8">
              <KBGrowthChart />
              <SatisfactionWidget />
            </div>

            {/* Supervisor Table */}
            <SupervisorTable />
          </div>
        </main>
      </div>
    </div>
  )
}
