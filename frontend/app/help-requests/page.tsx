"use client"

import { useState, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Clock, MessageSquare, User, X, Send, Filter } from "lucide-react"
import { fetchHelpRequests, resolveHelpRequest } from "@/lib/api"

interface HelpRequest {
  id: string;
  question: string;
  caller_id: string;
  caller_phone?: string;
  status: string;
  created_at: string;
  resolved_at?: string;
  priority?: string;
}

export default function HelpRequestsPage() {
  const [selectedRequest, setSelectedRequest] = useState<string | null>(null)
  const [responseText, setResponseText] = useState("")
  const [statusFilter, setStatusFilter] = useState<string>("pending")
  const [helpRequests, setHelpRequests] = useState<HelpRequest[]>([])
  const [loading, setLoading] = useState(true)

  // Fetch help requests from backend
  useEffect(() => {
    loadHelpRequests()
  }, [])

  const loadHelpRequests = async () => {
    try {
      setLoading(true)
      const requests = await fetchHelpRequests()
      setHelpRequests(requests)
    } catch (error) {
      console.error("Failed to fetch help requests:", error)
    } finally {
      setLoading(false)
    }
  }

  // Filter help requests based on selected status
  const filteredRequests = helpRequests.filter(request => 
    statusFilter === "all" || request.status === statusFilter
  )

  const getStatusColor = (status: string) => {
    switch (status) {
      case "pending":
        return "bg-yellow-500/10 text-yellow-500"
      case "resolved":
        return "bg-green-500/10 text-green-500"
      case "unresolved":
        return "bg-red-500/10 text-red-500"
      default:
        return "bg-gray-500/10 text-gray-500"
    }
  }

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case "high":
        return "bg-red-500/10 text-red-500"
      case "medium":
        return "bg-orange-500/10 text-orange-500"
      case "low":
        return "bg-gray-500/10 text-gray-500"
      default:
        return "bg-gray-500/10 text-gray-500"
    }
  }

  const handleRespond = (requestId: string) => {
    setSelectedRequest(requestId)
    setResponseText("")
  }

  const handleSendResponse = async () => {
    if (responseText.trim() && selectedRequest) {
      try {
        await resolveHelpRequest(selectedRequest, responseText)
        await loadHelpRequests() // Refresh the list
        setSelectedRequest(null)
        setResponseText("")
        alert("Response sent successfully!")
      } catch (error) {
        console.error("Failed to resolve help request:", error)
        alert("Failed to send response. Please try again.")
      }
    }
  }

  const handleCloseModal = () => {
    setSelectedRequest(null)
    setResponseText("")
  }

  if (loading) {
    return (
      <div className="p-8">
        <div className="text-center py-12">
          <p className="text-muted-foreground">Loading help requests...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="p-8 space-y-8">
      <div className="space-y-4">
        {/* Summary and Filter Controls */}
        <div className="bg-card border border-border rounded-lg p-4 mb-6">
          <div className="flex items-center justify-between mb-4">
            <div>
              <h2 className="text-lg font-semibold">Help Requests</h2>
              <p className="text-sm text-muted-foreground">
                Showing {filteredRequests.length} of {helpRequests.length} requests
                {statusFilter !== "all" && ` (filtered by ${statusFilter})`}
              </p>
            </div>
            <div className="flex items-center gap-2">
              <Filter className="w-4 h-4 text-muted-foreground" />
              <span className="text-sm font-medium text-muted-foreground">Filter by status:</span>
            </div>
          </div>
          <div className="flex gap-2">
            {[
              { value: "all", label: "All", count: helpRequests.length },
              { value: "pending", label: "Pending", count: helpRequests.filter(r => r.status === "pending").length },
              { value: "resolved", label: "Resolved", count: helpRequests.filter(r => r.status === "resolved").length },
              { value: "unresolved", label: "Unresolved", count: helpRequests.filter(r => r.status === "unresolved").length }
            ].map((filter) => (
              <button
                key={filter.value}
                onClick={() => setStatusFilter(filter.value)}
                className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-colors ${
                  statusFilter === filter.value
                    ? "bg-primary text-primary-foreground"
                    : "bg-secondary text-secondary-foreground hover:bg-secondary/80"
                }`}
              >
                {filter.label} ({filter.count})
              </button>
            ))}
          </div>
        </div>

        <div className="grid gap-4">
          {filteredRequests.length > 0 ? (
            filteredRequests.map((request) => (
              <Card key={request.id} className="p-6 hover:shadow-lg transition-shadow">
                <div className="flex items-start justify-between">
                  <div className="space-y-3 flex-1">
                    <div className="flex items-center gap-3">
                      <h3 className="text-lg font-semibold">{request.question}</h3>
                      <Badge className={getStatusColor(request.status)}>
                        {request.status}
                      </Badge>
                      {request.priority && (
                        <Badge className={getPriorityColor(request.priority)}>
                          {request.priority}
                        </Badge>
                      )}
                    </div>

                    <div className="flex items-center gap-6 text-sm text-muted-foreground">
                      <div className="flex items-center gap-2">
                        <User className="w-4 h-4" />
                        <span>{request.caller_id}</span>
                      </div>
                      <div className="flex items-center gap-2">
                        <Clock className="w-4 h-4" />
                        <span>{new Date(request.created_at).toLocaleString()}</span>
                      </div>
                    </div>
                  </div>

                  {request.status === "pending" && (
                    <button
                      onClick={() => handleRespond(request.id)}
                      className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2"
                    >
                      <MessageSquare className="w-4 h-4" />
                      <span>Respond</span>
                    </button>
                  )}
                </div>
              </Card>
            ))
          ) : (
            <div className="text-center py-12">
              <MessageSquare className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
              <p className="text-muted-foreground">
                {statusFilter === "all" 
                  ? "No help requests found." 
                  : `No ${statusFilter} help requests found.`
                }
              </p>
            </div>
          )}
        </div>
      </div>

      {/* Response Modal */}
      {selectedRequest && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-2xl p-6 space-y-4">
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-semibold">Respond to Request</h3>
              <button
                onClick={handleCloseModal}
                className="p-2 hover:bg-secondary rounded-lg transition-colors"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            <div className="space-y-2">
              <label htmlFor="response" className="text-sm font-medium">
                Your Response
              </label>
              <textarea
                id="response"
                value={responseText}
                onChange={(e) => setResponseText(e.target.value)}
                placeholder="Type your response here..."
                rows={6}
                className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary resize-none"
              />
            </div>

            <div className="flex gap-3 justify-end">
              <button
                onClick={handleCloseModal}
                className="px-4 py-2 border rounded-lg hover:bg-secondary transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={handleSendResponse}
                disabled={!responseText.trim()}
                className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <Send className="w-4 h-4" />
                Send Response
              </button>
            </div>
          </Card>
        </div>
      )}
    </div>
  )
}
