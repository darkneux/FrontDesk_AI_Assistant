"use client"

import { Play } from "lucide-react"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"

export function RemindersWidget() {
  return (
    <Card className="bg-white shadow-sm border-0">
      <CardContent className="p-6">
        <div className="flex items-center justify-between">
          <div>
            <p className="text-sm text-muted-foreground mb-1">Next Task</p>
            <h3 className="text-lg font-semibold text-foreground">Review Supervisor Applications</h3>
          </div>
          <Button className="bg-primary hover:bg-primary/90 text-primary-foreground rounded-lg" size="sm">
            <Play className="w-4 h-4 mr-2" />
            Start
          </Button>
        </div>
      </CardContent>
    </Card>
  )
}
