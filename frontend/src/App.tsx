import { useRef, useState, type DragEvent, type FormEvent } from "react"
import {
  AlertCircle,
  BookOpen,
  ChevronDown,
  CloudUpload,
  Download,
  FileImage,
  LoaderCircle,
  Moon,
  Sparkles,
  Sun,
  X,
} from "lucide-react"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Switch } from "@/components/ui/switch"
import "./gallery.css"

type Theme = "dark" | "light"

type ProcessResult = {
  image?: string
  summary?: string
  ocr_confidence?: number
  image_prompt?: string
  evaluation?: {
    faithfulness_score?: number
    hallucination?: boolean
  }
}

const apiBaseUrl = (import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000").replace(/\/$/, "")
const unsplashImage =
  "https://images.unsplash.com/photo-1507842217343-583bb7270b66?auto=format&fit=crop&w=2000&q=85"
const allowedImageTypes = new Set(["image/jpeg", "image/png", "image/webp"])
const maxUploadBytes = 200 * 1024 * 1024

function App() {
  const [theme, setTheme] = useState<Theme>("dark")
  const [bookName, setBookName] = useState("")
  const [authorName, setAuthorName] = useState("")
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [isDragging, setIsDragging] = useState(false)
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [error, setError] = useState("")
  const [result, setResult] = useState<ProcessResult | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  function chooseFile(file?: File) {
    if (!file) return
    if (!allowedImageTypes.has(file.type)) {
      setError("Choose a JPG, PNG, or WebP image.")
      return
    }
    if (file.size > maxUploadBytes) {
      setError("Images must be 200MB or smaller.")
      return
    }

    setSelectedFile(file)
    setResult(null)
    setError("")
  }

  function handleDrop(event: DragEvent<HTMLLabelElement>) {
    event.preventDefault()
    setIsDragging(false)
    chooseFile(event.dataTransfer.files[0])
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (!selectedFile) {
      setError("Add a page image to begin.")
      return
    }

    setError("")
    setResult(null)
    setIsSubmitting(true)

    const query = new URLSearchParams({
      book_name: bookName,
      author_name: authorName,
    })
    const formData = new FormData()
    formData.append("file", selectedFile)

    try {
      const response = await fetch(`${apiBaseUrl}/process-page/?${query}`, {
        method: "POST",
        body: formData,
      })
      const payload = (await response.json()) as ProcessResult & { detail?: string }

      if (!response.ok) {
        const message = response.status >= 500
          ? "The page could not be processed. Check the backend logs and try again."
          : payload.detail ?? `Request failed (${response.status}).`
        throw new Error(message)
      }

      setResult(payload)
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "The page could not be processed.",
      )
    } finally {
      setIsSubmitting(false)
    }
  }

  const imageData = result?.image ? `data:image/png;base64,${result.image}` : ""
  const confidence = result?.ocr_confidence ?? 0
  const faithfulness = result?.evaluation?.faithfulness_score
  const hasGeneratedImage = Boolean(imageData)

  return (
    <main className={`bookvision ${theme}`}>
      <div className="app-shell">
        <header className="topbar">
          <a className="brand" href="#top" aria-label="BookVision home">
            <span className="brand-symbol"><BookOpen aria-hidden="true" /></span>
            <span className="brand-name">BOOKVISION</span>
          </a>
          <div className="topbar-meta">
            <span className="edition-label">VISUAL READING ROOM</span>
            <span className="topbar-divider" aria-hidden="true" />
            <label className="theme-control" htmlFor="theme-switch">
              <Sun aria-hidden="true" />
              <Switch
                id="theme-switch"
                checked={theme === "light"}
                onCheckedChange={(checked) => setTheme(checked ? "light" : "dark")}
                aria-label="Use light theme"
              />
              <Moon aria-hidden="true" />
            </label>
          </div>
        </header>

        <section className="intro" id="top" aria-labelledby="page-title">
          <div>
            <p className="eyebrow"><span /> THE GALLERY AFTER HOURS</p>
            <h1 id="page-title">BookVision</h1>
          </div>
          <p className="intro-note">A page, translated into a scene.</p>
        </section>

        <div className="studio-grid">
          <section className="artwork-column" aria-label="Artwork preview">
            <div className="artwork-toolbar">
              <span className="canvas-label">
                <span className="canvas-mark" aria-hidden="true" />
                {hasGeneratedImage ? "GENERATED SCENE" : "THE CANVAS"}
              </span>
              <Badge variant="outline" className="studio-badge">
                {hasGeneratedImage ? "READY TO VIEW" : "STUDIO 01"}
              </Badge>
            </div>

            <figure className="artwork-stage">
              {hasGeneratedImage ? (
                <img
                  className="generated-artwork"
                  src={imageData}
                  alt={`Generated scene${bookName ? ` from ${bookName}` : ""}`}
                />
              ) : (
                <>
                  <img
                    className="unsplash-backdrop"
                    src={unsplashImage}
                    alt="A quiet library lined with books"
                  />
                  <div className="stage-shade" aria-hidden="true" />
                  <div className="empty-scene">
                    <span className="scene-index">01 <span>/</span> THE READING ROOM</span>
                    <h2>{isSubmitting ? "Finding the scene…" : "A story, reframed."}</h2>
                    <p>{isSubmitting ? "The page is being read and illustrated." : "Every page holds another world."}</p>
                    {isSubmitting && <LoaderCircle className="stage-loader" aria-hidden="true" />}
                  </div>
                  <a
                    className="image-credit"
                    href="https://unsplash.com"
                    target="_blank"
                    rel="noreferrer"
                  >
                    IMAGE VIA UNSPLASH
                  </a>
                </>
              )}
              {hasGeneratedImage && (
                <figcaption className="artwork-caption">
                  <span>{bookName || "Untitled book"}{authorName ? ` · ${authorName}` : ""}</span>
                  <a
                    className="download-link"
                    href={imageData}
                    download={`${bookName.trim() || "bookvision"}-scene.png`}
                    aria-label="Download generated scene"
                    title="Download generated scene"
                  >
                    <Download aria-hidden="true" />
                  </a>
                </figcaption>
              )}
            </figure>
            <div className="canvas-footer">
              <span>PAGE / IMAGE STUDY</span>
              <span>{hasGeneratedImage ? "SCENE 01" : "NO. 001 — 2026"}</span>
            </div>
          </section>

          <aside className="detail-rail" aria-label="Page details and analysis">
            <div className="rail-heading">
              <p className="rail-kicker">01 / THE SOURCE</p>
              <h2>Page details</h2>
            </div>

            <form className="page-form" onSubmit={handleSubmit}>
              <div className="upload-field">
                <div className="field-heading">
                  <label htmlFor="page-image">Page image</label>
                  <span>JPG · PNG · WEBP · MAX 200MB</span>
                </div>
                <input
                  ref={fileInputRef}
                  className="visually-hidden"
                  id="page-image"
                  type="file"
                  accept="image/jpeg,image/png,image/webp"
                  onChange={(event) => chooseFile(event.currentTarget.files?.[0])}
                  aria-label="Choose a book page image"
                />
                {selectedFile ? (
                  <div className="selected-file">
                    <span className="file-icon"><FileImage aria-hidden="true" /></span>
                    <span className="file-copy">
                      <strong>{selectedFile.name}</strong>
                      <small>{(selectedFile.size / 1024 / 1024).toFixed(1)} MB · Ready</small>
                    </span>
                    <Button
                      type="button"
                      variant="ghost"
                      size="icon"
                      className="remove-file"
                      onClick={() => {
                        setSelectedFile(null)
                        setResult(null)
                        if (fileInputRef.current) fileInputRef.current.value = ""
                      }}
                      aria-label="Remove selected image"
                    >
                      <X aria-hidden="true" />
                    </Button>
                    <Button
                      type="button"
                      variant="ghost"
                      className="change-file"
                      onClick={() => fileInputRef.current?.click()}
                    >
                      Change
                    </Button>
                  </div>
                ) : (
                  <label
                    className={`upload-zone${isDragging ? " is-dragging" : ""}`}
                    htmlFor="page-image"
                    onDragOver={(event) => {
                      event.preventDefault()
                      setIsDragging(true)
                    }}
                    onDragLeave={() => setIsDragging(false)}
                    onDrop={handleDrop}
                  >
                    <CloudUpload className="upload-icon" aria-hidden="true" />
                    <span className="upload-copy">
                      <strong>Drop a page image</strong>
                      <small>or browse from your device</small>
                    </span>
                    <span className="browse-action">Browse</span>
                  </label>
                )}
              </div>

              <div className="field-group">
                <label htmlFor="book-title">Book title</label>
                <Input
                  id="book-title"
                  value={bookName}
                  onChange={(event) => setBookName(event.currentTarget.value)}
                  placeholder="e.g. The Secret Garden"
                  autoComplete="off"
                />
              </div>
              <div className="field-group">
                <label htmlFor="book-author">Author <span>OPTIONAL</span></label>
                <Input
                  id="book-author"
                  value={authorName}
                  onChange={(event) => setAuthorName(event.currentTarget.value)}
                  placeholder="e.g. Frances Hodgson Burnett"
                  autoComplete="off"
                />
              </div>

              {error && <p className="form-error" role="alert"><AlertCircle aria-hidden="true" /> {error}</p>}
              <Button className="generate-button" type="submit" disabled={isSubmitting}>
                {isSubmitting ? (
                  <LoaderCircle className="spin-icon" aria-hidden="true" />
                ) : (
                  <Sparkles aria-hidden="true" />
                )}
                {isSubmitting ? "Reading the page" : "Imagine this page"}
              </Button>
            </form>

            {result && (
              <section className="analysis-section" aria-live="polite">
                <div className="analysis-heading">
                  <p className="rail-kicker">02 / THE READING</p>
                  <h2>Reading notes</h2>
                </div>
                <p className="analysis-summary">
                  {result.summary || "No page analysis was returned."}
                </p>
                <div className="metrics-row">
                  <div className="metric">
                    <span>OCR CONFIDENCE</span>
                    <strong>{new Intl.NumberFormat(undefined, { style: "percent", maximumFractionDigits: 0 }).format(confidence)}</strong>
                  </div>
                  <div className="metric">
                    <span>FAITHFULNESS</span>
                    <strong>{faithfulness ?? "—"}<small>{faithfulness === undefined ? "" : " / 5"}</small></strong>
                  </div>
                </div>
                {result.evaluation?.hallucination && (
                  <p className="review-note"><AlertCircle aria-hidden="true" /> Review the scene against the source text.</p>
                )}
                {result.image_prompt && (
                  <details className="prompt-details">
                    <summary>Image prompt <ChevronDown aria-hidden="true" /></summary>
                    <p>{result.image_prompt}</p>
                  </details>
                )}
              </section>
            )}

            <div className="rail-footer">
              <span>BOOKVISION</span>
              <span>PAGE / IMAGE STUDIO</span>
            </div>
          </aside>
        </div>
      </div>
    </main>
  )
}

export default App
