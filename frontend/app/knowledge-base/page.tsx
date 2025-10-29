"use client"

import { useState, useEffect } from "react"
import { Card } from "@/components/ui/card"
import { BookOpen, Search, Tag, X, Plus } from "lucide-react"
import { fetchKnowledgeBaseArticles, createKnowledgeBaseArticle, searchKnowledgeBaseArticles } from "@/lib/api"

interface KnowledgeArticle {
  id: string;
  question: string;
  answer: string;
  source: string;
  created_at: string;
}

export default function KnowledgeBasePage() {
  const [showAddModal, setShowAddModal] = useState(false)
  const [newArticle, setNewArticle] = useState({
    question: "",
    answer: "",
  })
  const [articles, setArticles] = useState<KnowledgeArticle[]>([])
  const [searchTerm, setSearchTerm] = useState("")

  const getKnowledgeArticles = async () => {
    try {
      const fetchedArticles = await fetchKnowledgeBaseArticles();
      setArticles(fetchedArticles);
    } catch (error) {
      console.error("Failed to fetch knowledge base articles:", error);
    }
  };

  useEffect(() => {
    getKnowledgeArticles();
  }, []);

  const handleAddArticle = () => {
    setShowAddModal(true)
  }

  const handleCloseModal = () => {
    setShowAddModal(false)
    setNewArticle({
      question: "",
      answer: "",
    })
  }

  const handleSubmitArticle = async () => {
    if (newArticle.question && newArticle.answer) {
      try {
        await createKnowledgeBaseArticle({ ...newArticle, source: "manual" });
        handleCloseModal();
        getKnowledgeArticles(); // Refresh the list
      } catch (error) {
        console.error("Failed to create article:", error);
        alert("Failed to create article. Please try again.");
      }
    }
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setNewArticle({
      ...newArticle,
      [e.target.name]: e.target.value,
    })
  }

  const handleSearch = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const query = e.target.value;
    setSearchTerm(query);
    if (query.trim() === "") {
      getKnowledgeArticles(); // If search term is empty, show all articles
    } else {
      try {
        const searchedArticles = await searchKnowledgeBaseArticles(query);
        setArticles(searchedArticles);
      } catch (error) {
        console.error("Failed to search articles:", error);
      }
    }
  }

  return (
    <div className="p-8 space-y-8">
      <div className="space-y-6">
        <div className="flex items-center justify-between">
          <button
            onClick={handleAddArticle}
            className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2"
          >
            <Plus className="w-4 h-4" />
            Add Article
          </button>
        </div>

        <div className="relative">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-muted-foreground w-5 h-5" />
          <input
            type="text"
            placeholder="Search articles..."
            className="w-full pl-10 pr-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
            value={searchTerm}
            onChange={handleSearch}
          />
        </div>

        <div className="grid gap-6 md:grid-cols-2">
          {articles.length > 0 ? (
            articles.map((article) => (
              <Card key={article.id} className="p-6 hover:shadow-lg transition-shadow cursor-pointer">
                <div className="space-y-4">
                  <div className="flex items-start justify-between">
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center">
                        <BookOpen className="w-5 h-5 text-primary" />
                      </div>
                      <div>
                        <h3 className="font-semibold">{article.question}</h3>
                        <p className="text-sm text-muted-foreground">{article.source}</p>
                      </div>
                    </div>
                  </div>

                  <div className="flex items-center gap-2 flex-wrap">
                    <span
                      className="px-2 py-1 bg-secondary text-secondary-foreground text-xs rounded-full flex items-center gap-1"
                    >
                      <Tag className="w-3 h-3" />
                      {article.source}
                    </span>
                  </div>

                  <div className="flex items-center justify-between text-sm text-muted-foreground pt-2 border-t">
                    <span>Created: {new Date(article.created_at).toLocaleString()}</span>
                  </div>
                </div>
              </Card>
            ))
          ) : (
            <p>No knowledge base articles found.</p>
          )}
        </div>
      </div>

      {/* Add Article Modal */}
      {showAddModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-2xl p-6 space-y-4 max-h-[90vh] overflow-y-auto">
            <div className="flex items-center justify-between">
              <h3 className="text-xl font-semibold">Add New Article</h3>
              <button
                onClick={handleCloseModal}
                className="p-2 hover:bg-secondary rounded-lg transition-colors"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            <div className="space-y-4">
              <div className="space-y-2">
                <label htmlFor="question" className="text-sm font-medium">
                  Question <span className="text-red-500">*</span>
                </label>
                <input
                  id="question"
                  name="question"
                  type="text"
                  value={newArticle.question}
                  onChange={handleChange}
                  placeholder="e.g., How to Schedule Appointments"
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary"
                />
              </div>

              <div className="space-y-2">
                <label htmlFor="answer" className="text-sm font-medium">
                  Answer <span className="text-red-500">*</span>
                </label>
                <textarea
                  id="answer"
                  name="answer"
                  value={newArticle.answer}
                  onChange={handleChange}
                  placeholder="Write your article content here..."
                  rows={8}
                  className="w-full px-4 py-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-primary resize-none"
                />
              </div>
            </div>

            <div className="flex gap-3 justify-end">
              <button
                onClick={handleCloseModal}
                className="px-4 py-2 border rounded-lg hover:bg-secondary transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={handleSubmitArticle}
                disabled={!newArticle.question || !newArticle.answer}
                className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 transition-colors flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <Plus className="w-4 h-4" />
                Create Article
              </button>
            </div>
          </Card>
        </div>
      )}
    </div>
  )
}
