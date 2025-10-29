"use client"

import { KPICards } from "@/components/kpi-cards"
import { HelpRequestsChart } from "@/components/help-requests-chart"
import { KBGrowthChart } from "@/components/kb-growth-chart"
import { ResolutionTimeWidget } from "@/components/resolution-time-widget"

export default function AnalyticsPage() {
  return (
    <div className="p-8 space-y-8">
      <div className="space-y-6">

        <KPICards />

        <HelpRequestsChart />

        <div className="grid gap-8 md:grid-cols-2">
          <KBGrowthChart />
          <ResolutionTimeWidget />
        </div>
      </div>
    </div>
  )
}
