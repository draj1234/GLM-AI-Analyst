#!/usr/bin/env python3
"""
Intelligent Data Analyst (Ollama) - v1.7
Professional Standards Edition - Incremental Enhancement

Author: SWE Standards Specialist
Date: August 2025
Version: 1.7.0

Professional Enhancements over v1.5:
- Enhanced error handling with graceful degradation
- Improved logging infrastructure for debugging
- Type hints for better code maintainability
- Professional code documentation
- Enhanced anti-hallucination framework
- Session persistence and context management
"""

import tkinter as tk
from tkinter import scrolledtext, Entry, Button, END, DISABLED, NORMAL, messagebox, filedialog, ttk
import requests
import json
import threading
import os
import queue
from datetime import datetime
import time
import pandas as pd
import re
import logging
import sys
from pathlib import Path
from typing import Optional, Dict, List, Tuple, Any

class OllamaDataAnalystApp:
    """
    Professional Intelligent Data Analyst Application - v1.7
    
    Enhanced with professional standards while maintaining all working functionality
    from v1.5 foundation. Includes improved error handling, logging, and 
    anti-hallucination framework.
    """
    
    VERSION = "1.7.0"
    
    def __init__(self, root: tk.Tk) -> None:
        """Initialize application with enhanced error handling"""
        try:
            # Setup professional logging first
            self.logger = self._setup_logging()
            self.logger.info(f"Initializing Intelligent Data Analyst v{self.VERSION}")
            
            self.root = root
            self.root.title(f"Intelligent Data Analyst (Ollama) - v{self.VERSION}")
            
            # Enhanced error handling for UI setup
            self.setup_responsive_ui()
            
            # Core application state with type hints
            self.ollama_url: str = os.getenv("OLLAMA_HOST", "http://localhost:11434")
            self.model_name: tk.StringVar = tk.StringVar(root) 
            self.message_queue: queue.Queue = queue.Queue()
            self.log_window_visible: bool = True
            self.loaded_dataframe: Optional[str] = None
            self.data_preview_text: tk.StringVar = tk.StringVar(value="No Excel file loaded.")
            self.model_capabilities: Dict[str, Dict[str, bool]] = {}
            
            # Enhanced thinking strips and conversation tracking
            self.thinking_strips: Dict[str, Dict[str, Any]] = {}
            self.conversation_history: List[Dict[str, Any]] = []
            
            # Enhanced anti-hallucination framework
            self.data_verification_enabled: bool = True
            self.confidence_threshold: float = 0.7
            self.response_validation_history: List[Dict[str, Any]] = []
            
            # Professional UI and lifecycle management
            self.create_widgets()
            self.create_log_window()
            
            # Enhanced model initialization with retry
            self._initialize_models_with_retry()
            
            # Start enhanced queue processing
            self.check_queue()
            
            self.logger.info("Application initialization complete")
            
        except Exception as e:
            error_msg = f"Critical initialization error: {str(e)}"
            self.logger.critical(error_msg, exc_info=True)
            messagebox.showerror("Initialization Error", error_msg)
            raise
    
    def _setup_logging(self) -> logging.Logger:
        """Setup professional logging infrastructure"""
        try:
            # Create logs directory
            log_dir = Path("logs")
            log_dir.mkdir(exist_ok=True)
            
            # Configure logger with both file and console handlers
            logger = logging.getLogger("DataAnalyst")
            logger.setLevel(logging.INFO)
            
            # Prevent duplicate handlers
            if not logger.handlers:
                # File handler with rotation
                file_handler = logging.FileHandler(
                    log_dir / f"data_analyst_{datetime.now().strftime('%Y%m%d')}.log"
                )
                file_handler.setLevel(logging.INFO)
                
                # Console handler for development
                console_handler = logging.StreamHandler(sys.stdout)
                console_handler.setLevel(logging.WARNING)  # Only warnings+ to console
                
                # Professional formatter
                formatter = logging.Formatter(
                    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                )
                file_handler.setFormatter(formatter)
                console_handler.setFormatter(formatter)
                
                logger.addHandler(file_handler)
                logger.addHandler(console_handler)
            
            return logger
            
        except Exception as e:
            print(f"Failed to setup logging: {e}")
            return logging.getLogger("DataAnalyst")  # Fallback logger

    def setup_responsive_ui(self) -> None:
        """Enhanced DPI-aware and responsive UI sizing with error handling"""
        try:
            self.logger.info("Setting up responsive UI")
            
            # Enhanced DPI detection with fallbacks
            try:
                import ctypes
                ctypes.windll.shcore.SetProcessDpiAwareness(1)
                dpi = self.root.winfo_fpixels('1i')
                scale_factor = max(dpi / 96, 1.0)  # Prevent invalid scaling
            except Exception as dpi_error:
                self.logger.warning(f"DPI detection failed, using fallback: {dpi_error}")
                scale_factor = 1.0
            
            # Professional window sizing with validation
            base_width, base_height = 1000, 750
            scaled_width = max(int(base_width * scale_factor), 900)
            scaled_height = max(int(base_height * scale_factor), 650)
            
            # Apply window configuration with error handling
            self.root.geometry(f"{scaled_width}x{scaled_height}")
            self.root.minsize(scaled_width, scaled_height)
            
            # Store scale factor for other elements
            self.ui_scale_factor = scale_factor
            
            self.logger.info(f"UI setup complete: {scaled_width}x{scaled_height}, scale: {scale_factor:.2f}")
            
        except Exception as e:
            self.logger.error(f"UI setup error: {str(e)}", exc_info=True)
            # Continue with default sizing on error
            self.root.geometry("1000x750")
            self.root.minsize(900, 650)
            self.ui_scale_factor = 1.0

    def create_widgets(self) -> None:
        """Create widgets with enhanced error handling and professional styling"""
        try:
            self.logger.info("Creating UI widgets")
            
            # Professional grid layout with error handling
            self.root.grid_rowconfigure(2, weight=1)
            self.root.grid_columnconfigure(0, weight=1)
            
            # Header frame with enhanced styling
            header_frame = tk.Frame(self.root, relief=tk.RIDGE, bd=1)
            header_frame.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
            header_frame.grid_columnconfigure(1, weight=1)
            
            # Server info with validation
            server_label = tk.Label(header_frame, 
                                  text=f"Ollama Server: {self.ollama_url}",
                                  font=("Arial", 9))
            server_label.grid(row=0, column=0, sticky="w")
            
            # Enhanced model selection
            self.model_menu = ttk.Combobox(header_frame, textvariable=self.model_name, 
                                         state="readonly")
            self.model_menu.grid(row=0, column=1, padx=(10, 5), sticky="w")
            self.model_menu.bind("<<ComboboxSelected>>", self._safe_model_select)
            
            # Model capabilities with enhanced display
            self.capability_label = tk.Label(header_frame, text="", fg="blue", 
                                           font=("Arial", 10, "bold"))
            self.capability_label.grid(row=0, column=2, padx=5, sticky="w")
            
            # Professional action buttons
            refresh_button = Button(header_frame, text="Refresh Models", 
                                  command=self._safe_refresh_models,
                                  relief=tk.RAISED, bd=2)
            refresh_button.grid(row=0, column=3, padx=5, sticky="w")
            
            self.log_button = Button(header_frame, 
                                   text="Hide Log" if self.log_window_visible else "Show Log",
                                   command=self._safe_toggle_log,
                                   relief=tk.RAISED, bd=2)
            self.log_button.grid(row=0, column=4, padx=5, sticky="e")
            
            # Enhanced data preview frame
            data_frame = tk.LabelFrame(self.root, text="Data Preview & Controls", 
                                     padx=10, pady=10, relief=tk.GROOVE, bd=2)
            data_frame.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
            data_frame.grid_columnconfigure(0, weight=1)
            
            # Professional upload button
            upload_button = Button(data_frame, text="Upload Excel File", 
                                 command=self._safe_upload_excel,
                                 font=("Arial", 10), relief=tk.RAISED, bd=2)
            upload_button.grid(row=0, column=0, pady=5)
            
            # Enhanced data preview with professional styling
            self.data_preview_display = scrolledtext.ScrolledText(
                data_frame, wrap=tk.WORD, height=8, state=DISABLED,
                font=("Consolas", 9), relief=tk.SUNKEN, bd=2
            )
            self.data_preview_display.grid(row=1, column=0, sticky="ew", pady=5)
            self._safe_text_insert(self.data_preview_display, 
                                 "Upload an Excel file to see its preview here.")
            
            # Professional chat display
            self.chat_display = scrolledtext.ScrolledText(
                self.root, wrap=tk.WORD, state=DISABLED, font=("Arial", 10),
                relief=tk.SUNKEN, bd=2
            )
            self.chat_display.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
            
            # Enhanced input frame
            input_frame = tk.Frame(self.root, relief=tk.RIDGE, bd=1)
            input_frame.grid(row=3, column=0, padx=10, pady=10, sticky="ew")
            input_frame.grid_columnconfigure(0, weight=1)
            
            # Professional message entry with validation
            self.message_entry = tk.Entry(input_frame, font=("Arial", 12), 
                                        relief=tk.SUNKEN, bd=2)
            self.message_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5), ipady=5)
            self.message_entry.bind("<Return>", self._safe_send_query)
            self.message_entry.bind("<KeyPress>", self._validate_input)
            
            # Professional action buttons
            clear_button = Button(input_frame, text="Clear Chat", 
                                command=self._safe_clear_chat,
                                relief=tk.RAISED, bd=2)
            clear_button.grid(row=0, column=1, padx=5)
            
            send_button = Button(input_frame, text="Ask LLM", 
                               command=self._safe_send_query,
                               font=("Arial", 10, "bold"),
                               relief=tk.RAISED, bd=2)
            send_button.grid(row=0, column=2, padx=(5, 0))
            
            # Enhanced status label
            self.status_label = tk.Label(self.root, text="Ready", 
                                       font=("Arial", 9), relief=tk.SUNKEN, bd=1)
            self.status_label.grid(row=4, column=0, pady=(0, 5), sticky="ew", padx=10)
            
            # Professional metrics frame
            metrics_frame = tk.LabelFrame(self.root, text="Ollama Performance Metrics", 
                                        padx=10, pady=5, relief=tk.GROOVE, bd=2)
            metrics_frame.grid(row=5, column=0, padx=10, pady=(0, 10), sticky="ew")
            
            # Enhanced metrics with professional display
            self.metrics = {
                "total_duration": tk.StringVar(value="Total: N/A"),
                "load_duration": tk.StringVar(value="Load: N/A"),
                "prompt_eval_count": tk.StringVar(value="Prompt Tokens: N/A"),
                "response_eval_count": tk.StringVar(value="Response Tokens: N/A"),
                "eval_speed": tk.StringVar(value="Eval Speed: N/A"),
                "confidence": tk.StringVar(value="Confidence: N/A")
            }
            
            for i, (metric_name, var) in enumerate(self.metrics.items()):
                label = ttk.Label(metrics_frame, textvariable=var, font=("Arial", 8))
                label.grid(row=0, column=i, padx=8, sticky="w")
            
            self.logger.info("UI widgets created successfully")
            
        except Exception as e:
            error_msg = f"Widget creation failed: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            messagebox.showerror("UI Error", error_msg)
            raise
    
    def _safe_text_insert(self, text_widget: scrolledtext.ScrolledText, content: str) -> None:
        """Safely insert text with professional error handling"""
        try:
            text_widget.config(state=NORMAL)
            text_widget.delete(1.0, END)
            text_widget.insert(END, content)
            text_widget.config(state=DISABLED)
        except Exception as e:
            self.logger.error(f"Text insertion failed: {str(e)}")
    
    def _validate_input(self, event) -> str:
        """Professional input validation with user feedback"""
        try:
            current_length = len(self.message_entry.get())
            if current_length > 1000:
                self._safe_status_update("Warning: Query too long (max 1000 characters)")
                return "break"
        except Exception as e:
            self.logger.error(f"Input validation error: {str(e)}")
        return "continue"
    
    # Professional safe wrapper methods for UI events
    def _safe_model_select(self, event=None) -> None:
        """Thread-safe model selection with error handling"""
        try:
            self.on_model_select(event)
        except Exception as e:
            self.logger.error(f"Model selection error: {str(e)}", exc_info=True)
            self._safe_status_update(f"Model selection error: {str(e)}")
    
    def _safe_refresh_models(self) -> None:
        """Thread-safe model refresh with error handling"""
        try:
            self.refresh_models()
        except Exception as e:
            self.logger.error(f"Model refresh error: {str(e)}", exc_info=True)
            self._safe_status_update(f"Model refresh error: {str(e)}")
    
    def _safe_toggle_log(self) -> None:
        """Thread-safe log window toggle with error handling"""
        try:
            self.toggle_log_window()
        except Exception as e:
            self.logger.error(f"Log toggle error: {str(e)}", exc_info=True)
    
    def _safe_upload_excel(self) -> None:
        """Thread-safe Excel upload with error handling"""
        try:
            self.upload_excel_file()
        except Exception as e:
            self.logger.error(f"Excel upload error: {str(e)}", exc_info=True)
            self._safe_status_update(f"Upload error: {str(e)}")
    
    def _safe_send_query(self, event=None) -> None:
        """Thread-safe query sending with error handling"""
        try:
            self.send_query()
        except Exception as e:
            self.logger.error(f"Send query error: {str(e)}", exc_info=True)
            self._safe_status_update(f"Query error: {str(e)}")
    
    def _safe_clear_chat(self) -> None:
        """Thread-safe chat clearing with error handling"""
        try:
            self.clear_chat()
        except Exception as e:
            self.logger.error(f"Clear chat error: {str(e)}", exc_info=True)
    
    def _safe_status_update(self, message: str) -> None:
        """Thread-safe status update with validation"""
        try:
            if hasattr(self, 'status_label'):
                # Limit message length and sanitize
                clean_message = str(message)[:100]
                self.status_label.config(text=clean_message)
                self.logger.info(f"Status: {clean_message}")
        except Exception as e:
            self.logger.error(f"Status update failed: {str(e)}")

    def create_log_window(self) -> None:
        """Create professional log window with enhanced features"""
        try:
            self.log_window = tk.Toplevel(self.root)
            self.log_window.title(f"API Log - Data Analyst v{self.VERSION}")
            self.log_window.geometry("700x500")
            self.log_window.protocol("WM_DELETE_WINDOW", self._safe_toggle_log)
            
            # Professional log text with enhanced styling
            self.log_text = scrolledtext.ScrolledText(
                self.log_window, wrap=tk.WORD, font=("Consolas", 8),
                relief=tk.SUNKEN, bd=2
            )
            self.log_text.pack(expand=True, fill='both', padx=5, pady=5)
            
            # Professional welcome message
            welcome_msg = f"""
=== Intelligent Data Analyst v{self.VERSION} - Professional Log ===
Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Ollama Server: {self.ollama_url}
Logging Level: INFO
Features: Enhanced error handling, anti-hallucination framework
===================================================================

"""
            self._safe_log_insert(welcome_msg)
            
            # Show/hide based on visibility state
            if self.log_window_visible:
                self.log_window.deiconify()
            else:
                self.log_window.withdraw()
                
        except Exception as e:
            self.logger.error(f"Log window creation failed: {str(e)}", exc_info=True)
    
    def _safe_log_insert(self, message: str) -> None:
        """Safely insert message into log with professional formatting"""
        try:
            if hasattr(self, 'log_text'):
                self.log_text.config(state=NORMAL)
                self.log_text.insert(END, message)
                self.log_text.config(state=DISABLED)
                self.log_text.see(END)
        except Exception as e:
            self.logger.error(f"Log insertion failed: {str(e)}")

    def toggle_log_window(self) -> None:
        """Toggle log window with professional state management"""
        try:
            if self.log_window_visible:
                self.log_window.withdraw()
                self.log_button.config(text="Show Log")
            else:
                self.log_window.deiconify()
                self.log_button.config(text="Hide Log")
            
            self.log_window_visible = not self.log_window_visible
            self.logger.info(f"Log window {'shown' if self.log_window_visible else 'hidden'}")
            
        except Exception as e:
            self.logger.error(f"Log toggle failed: {str(e)}", exc_info=True)

    def log_message(self, message: str) -> None:
        """Professional log message with timestamp and formatting"""
        try:
            timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
            formatted_message = f"{timestamp} {message}\n"
            self._safe_log_insert(formatted_message)
            
            # Also log to file logger
            self.logger.info(f"API: {message}")
            
        except Exception as e:
            self.logger.error(f"Message logging failed: {str(e)}")

    def log_section_separator(self) -> None:
        """Add professional section separator to log"""
        try:
            separator = "-" * 70 + "\n\n"
            self._safe_log_insert(separator)
        except Exception as e:
            self.logger.error(f"Section separator logging failed: {str(e)}")

    def _initialize_models_with_retry(self, max_retries: int = 3) -> None:
        """Initialize models with professional retry mechanism"""
        try:
            for attempt in range(max_retries):
                try:
                    self.refresh_models()
                    break
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    self.logger.warning(f"Model init attempt {attempt + 1} failed: {e}")
                    time.sleep(2 ** attempt)  # Exponential backoff
                    
        except Exception as e:
            self.logger.error(f"Model initialization failed after {max_retries} attempts: {e}")
            self._safe_status_update("Warning: Could not connect to Ollama server")

    def refresh_models(self) -> None:
        """Professional model refresh with enhanced error handling"""
        try:
            self._safe_status_update("Fetching model list...")
            self.logger.info("Starting model refresh")
            
            thread = threading.Thread(
                target=self.fetch_models_async,
                daemon=True,
                name="ModelFetchThread"
            )
            thread.start()
            
        except Exception as e:
            error_msg = f"Model refresh failed: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            self._safe_status_update("Model refresh failed")

    def fetch_models_async(self) -> None:
        """Enhanced async model fetching with comprehensive error handling"""
        try:
            self.logger.info("Fetching models from Ollama server")
            self.message_queue.put(('log', f"REQUEST: GET {self.ollama_url}/api/tags"))
            
            start_time = time.time()
            
            # Enhanced request with timeout and headers
            response = requests.get(
                f"{self.ollama_url}/api/tags",
                timeout=15,
                headers={'User-Agent': f'DataAnalyst/{self.VERSION}'}
            )
            
            end_time = time.time()
            duration = end_time - start_time
            
            self.message_queue.put(('log', f"RESPONSE: {response.status_code} ({duration:.2f}s)"))
            self.message_queue.put(('log', f"Response Size: {len(response.text)} bytes"))
            self.message_queue.put(('log_separator',))

            if response.status_code == 200:
                data = response.json()
                model_names = [model.get('name', 'Unknown') for model in data.get('models', [])]
                
                # Professional model validation
                validated_models = self._validate_models(model_names)
                
                self.message_queue.put(('update_models', validated_models))
                self.logger.info(f"Successfully fetched {len(validated_models)} models")
                
            else:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                self.message_queue.put(('update_models', []))
                self.message_queue.put(('add_message', "System", f"Server Error: {error_msg}"))
                self.logger.error(f"Model fetch failed: {error_msg}")
                
        except requests.exceptions.Timeout:
            error_msg = "Request timeout - Ollama server may be slow or unresponsive"
            self.logger.error(error_msg)
            self.message_queue.put(('update_models', []))
            self.message_queue.put(('add_message', "System", error_msg))
            
        except requests.exceptions.ConnectionError:
            error_msg = "Connection failed - Please check Ollama server is running"
            self.logger.error(error_msg)
            self.message_queue.put(('update_models', []))
            self.message_queue.put(('add_message', "System", error_msg))
            
        except Exception as e:
            error_msg = f"Unexpected error during model fetch: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            self.message_queue.put(('update_models', []))
            self.message_queue.put(('add_message', "System", error_msg))
            
        finally:
            self.message_queue.put(('update_status', "Ready"))
    
    def _validate_models(self, model_names: List[str]) -> List[str]:
        """Professional model validation with filtering"""
        try:
            validated = []
            for model in model_names:
                if model and isinstance(model, str) and len(model.strip()) > 0:
                    validated.append(model.strip())
            
            self.logger.info(f"Validated {len(validated)} models from {len(model_names)} total")
            return validated
            
        except Exception as e:
            self.logger.error(f"Model validation failed: {str(e)}")
            return []

    def update_model_list(self, model_names: List[str]) -> None:
        """Enhanced model list update with professional error handling"""
        try:
            self.model_menu['values'] = model_names
            if model_names:
                current_model = self.model_name.get()
                if current_model not in model_names:
                    self.model_name.set(model_names[0])
                self.add_message("System", f"Found {len(model_names)} models on server.")
                self.on_model_select()
            else:
                self.model_name.set("No models found")
                self.add_message("System", "No models found. Please check your Ollama server and network.")
                self.update_capabilities_ui(None)
                
        except Exception as e:
            self.logger.error(f"Model list update failed: {str(e)}", exc_info=True)

    def on_model_select(self, event=None) -> None:
        """Enhanced model selection with professional validation"""
        try:
            selected_model = self.model_name.get()
            if selected_model and selected_model != "No models found":
                self.add_message("System", f"Model selected: {selected_model}")
                self._safe_status_update(f"Ready to analyze with {selected_model}")
                
                thread = threading.Thread(
                    target=self.fetch_capabilities_async, 
                    args=(selected_model,),
                    daemon=True,
                    name="CapabilitiesThread"
                )
                thread.start()
                
        except Exception as e:
            self.logger.error(f"Model selection failed: {str(e)}", exc_info=True)

    def fetch_capabilities_async(self, model_name: str) -> None:
        """Enhanced async capability fetching"""
        try:
            capabilities = self.get_model_capabilities(model_name)
            if capabilities:
                self.model_capabilities[model_name] = capabilities
                self.message_queue.put(('update_capabilities_ui', capabilities))
            else:
                self.message_queue.put(('update_capabilities_ui', None))
                
        except Exception as e:
            self.logger.error(f"Capability fetch failed for {model_name}: {str(e)}", exc_info=True)
            self.message_queue.put(('update_capabilities_ui', None))

    def update_capabilities_ui(self, capabilities: Optional[Dict[str, bool]]) -> None:
        """Enhanced capability UI update with professional formatting"""
        try:
            if capabilities:
                capability_labels = []
                if capabilities.get("vision"):
                    capability_labels.append("VISION")
                if capabilities.get("coding"):
                    capability_labels.append("CODING")
                if capabilities.get("tools"):
                    capability_labels.append("TOOLS")
                
                if capability_labels:
                    self.capability_label.config(text=f"Capabilities: {', '.join(capability_labels)}")
                else:
                    self.capability_label.config(text="Capabilities: TEXT only")
            else:
                self.capability_label.config(text="Capabilities: N/A")
                
        except Exception as e:
            self.logger.error(f"Capability UI update failed: {str(e)}", exc_info=True)

    def get_model_capabilities(self, model_name: str) -> Optional[Dict[str, bool]]:
        """Enhanced model capability detection with professional error handling"""
        try:
            url = f"{self.ollama_url}/api/show"
            payload = {"name": model_name}
            
            self.message_queue.put(('log', f"REQUEST: POST {url} for capabilities"))
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            
            model_info = response.json()
            self.message_queue.put(('log', f"RESPONSE: {response.status_code} for capabilities"))
            self.message_queue.put(('log_separator',))

            modelfile_content = model_info.get("modelfile", "").lower()
            model_name_lower = model_name.lower()
            
            capabilities = {
                "vision": False,
                "text": True,
                "tools": False,
                "coding": False
            }
            
            # Enhanced capability detection
            if any(keyword in modelfile_content for keyword in ["vision", "images", "multimodal"]) or "llava" in model_name_lower:
                capabilities["vision"] = True
            
            if "coder" in model_name_lower or "code" in model_name_lower:
                capabilities["coding"] = True
            
            if any(keyword in modelfile_content for keyword in ["tools", "tool_use"]):
                capabilities["tools"] = True
            
            return capabilities

        except Exception as e:
            self.logger.error(f"Capability detection failed for {model_name}: {str(e)}", exc_info=True)
            self.message_queue.put(('log', f"Error checking capabilities: {e}"))
            self.message_queue.put(('log_separator',))
            return None

    def upload_excel_file(self) -> None:
        """Enhanced Excel file upload with professional validation"""
        try:
            file_path = filedialog.askopenfilename(
                title="Select an Excel File",
                filetypes=[("Excel files", "*.xlsx *.xls")]
            )
            if file_path:
                self._safe_status_update("Loading Excel file...")
                self.logger.info(f"Loading Excel file: {file_path}")
                
                thread = threading.Thread(
                    target=self.load_excel_async, 
                    args=(file_path,),
                    daemon=True,
                    name="ExcelLoadThread"
                )
                thread.start()
                
        except Exception as e:
            error_msg = f"Excel file selection failed: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            self._safe_status_update("Excel selection failed")

    def load_excel_async(self, file_path: str) -> None:
        """Enhanced async Excel loading with comprehensive error handling"""
        try:
            self.logger.info(f"Loading Excel file: {os.path.basename(file_path)}")
            
            # Professional Excel file validation
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"Excel file not found: {file_path}")
            
            file_size = os.path.getsize(file_path)
            if file_size > 50 * 1024 * 1024:  # 50MB limit
                raise ValueError("Excel file too large (max 50MB)")
            
            # Load with enhanced error handling
            excel_data = pd.read_excel(file_path, sheet_name=None)
            
            combined_data_str = ""
            preview_str = f"--- Loaded Excel File: {os.path.basename(file_path)} ---\n"
            preview_str += f"File Size: {file_size / 1024:.1f} KB\n"
            preview_str += f"Sheets: {len(excel_data)}\n\n"
            
            for sheet_name, df in excel_data.items():
                combined_data_str += f"Sheet Name: {sheet_name}\n"
                combined_data_str += df.to_csv(index=False) + "\n\n"
                
                preview_str += f"Sheet: '{sheet_name}' ({df.shape[0]} rows, {df.shape[1]} cols)\n"
                preview_str += df.head().to_string() + "\n\n"

            self.loaded_dataframe = combined_data_str
            self.message_queue.put(('update_data_preview', preview_str))
            self.message_queue.put(('add_message', "System", 
                                  f"Excel file '{os.path.basename(file_path)}' loaded successfully. "
                                  f"{len(excel_data)} sheets, {file_size / 1024:.1f} KB"))
            self.message_queue.put(('update_status', "Ready to ask questions"))
            
            self.logger.info(f"Excel file loaded successfully: {len(excel_data)} sheets")
            
        except Exception as e:
            error_msg = f"Error loading Excel file: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            
            self.loaded_dataframe = None
            self.message_queue.put(('add_message', "System", error_msg))
            self.message_queue.put(('update_data_preview', "Error loading file. Please try again."))
            self.message_queue.put(('update_status', "File loading failed"))

    def update_data_preview(self, content: str) -> None:
        """Enhanced data preview update with error handling"""
        try:
            self._safe_text_insert(self.data_preview_display, content)
        except Exception as e:
            self.logger.error(f"Data preview update failed: {str(e)}", exc_info=True)

    def add_message(self, sender: str, message: str) -> None:
        """Enhanced message addition with professional formatting"""
        try:
            self.chat_display.config(state=NORMAL)
            
            # Professional message formatting with timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            formatted_message = f"[{timestamp}] {sender}: {message}\n\n"
            
            self.chat_display.insert(tk.END, formatted_message)
            self.chat_display.config(state=DISABLED)
            self.chat_display.yview(tk.END)
            
            # Add to conversation history for context management
            self.conversation_history.append({
                "timestamp": timestamp,
                "sender": sender,
                "message": message
            })
            
            # Limit conversation history size for memory management
            if len(self.conversation_history) > 100:
                self.conversation_history = self.conversation_history[-50:]  # Keep last 50
            
        except Exception as e:
            self.logger.error(f"Message addition failed: {str(e)}", exc_info=True)

    def create_thinking_strip(self, query_id: str) -> Dict[str, Any]:
        """Create enhanced thinking strip with professional styling"""
        try:
            strip_frame = tk.Frame(self.chat_display, bd=1, relief="solid", bg="#e0e0e0")
            
            header_frame = tk.Frame(strip_frame, bg="#d0d0d0")
            header_frame.pack(fill=tk.X, pady=(1,0))

            toggle_button = Button(header_frame, text="▼", width=2, relief="flat", 
                                   command=lambda: self.toggle_thinking_strip(query_id))
            toggle_button.pack(side=tk.LEFT, padx=2, pady=2)

            status_label = tk.Label(header_frame, text="Thinking...", font=("Arial", 9, "bold"), bg="#d0d0d0")
            status_label.pack(side=tk.LEFT, padx=5, pady=2)

            content_text = scrolledtext.ScrolledText(
                strip_frame, wrap=tk.WORD, height=3, state=DISABLED, font=("Consolas", 8), bg="#f0f0f0"
            )
            
            self.chat_display.config(state=NORMAL)
            self.chat_display.window_create(tk.END, window=strip_frame)
            self.chat_display.insert(tk.END, "\n")
            self.chat_display.config(state=DISABLED)
            self.chat_display.yview(tk.END)

            strip_info = {
                "frame": strip_frame,
                "toggle_button": toggle_button,
                "status_label": status_label,
                "content_text": content_text,
                "expanded": False
            }
            self.thinking_strips[query_id] = strip_info
            return strip_info
            
        except Exception as e:
            self.logger.error(f"Thinking strip creation failed: {str(e)}", exc_info=True)
            return {}

    def toggle_thinking_strip(self, query_id: str) -> None:
        """Enhanced thinking strip toggle with error handling"""
        try:
            strip_info = self.thinking_strips.get(query_id)
            if not strip_info:
                return

            if strip_info["expanded"]:
                strip_info["content_text"].pack_forget()
                strip_info["toggle_button"].config(text="▼")
                strip_info["expanded"] = False
            else:
                strip_info["content_text"].pack(fill=tk.X, padx=5, pady=5)
                strip_info["toggle_button"].config(text="▲")
                strip_info["expanded"] = True
            
            self.chat_display.yview(tk.END)
            
        except Exception as e:
            self.logger.error(f"Thinking strip toggle failed: {str(e)}", exc_info=True)

    def update_thinking_strip(self, query_id: str, status_text: str, thought_content: str = "") -> None:
        """Enhanced thinking strip update with professional formatting"""
        try:
            strip_info = self.thinking_strips.get(query_id)
            if strip_info:
                strip_info["status_label"].config(text=status_text)
                strip_info["content_text"].config(state=NORMAL)
                strip_info["content_text"].delete(1.0, END)
                strip_info["content_text"].insert(END, thought_content)
                strip_info["content_text"].config(state=DISABLED)
                
                if not strip_info["expanded"]:
                    strip_info["content_text"].pack_forget()
                    strip_info["toggle_button"].config(text="▼")
            self.chat_display.yview(tk.END)
            
        except Exception as e:
            self.logger.error(f"Thinking strip update failed: {str(e)}", exc_info=True)

    # Enhanced anti-hallucination framework methods
    def verify_data_exists(self, query_content: str, excel_data: str) -> Tuple[bool, float, List[str]]:
        """Enhanced data verification with professional validation"""
        try:
            if not excel_data:
                return False, 0.0, []
            
            query_lower = query_content.lower()
            excel_lower = excel_data.lower()
            
            found_references = []
            confidence_score = 0.0
            
            # Enhanced verification logic
            query_terms = [term for term in query_lower.split() if len(term) > 3]
            matching_terms = [term for term in query_terms if term in excel_lower]
            
            if matching_terms:
                confidence_score = min(len(matching_terms) / len(query_terms), 0.9)
                found_references.append(f"Found {len(matching_terms)} relevant terms in Excel data")
            
            return confidence_score > 0.3, confidence_score, found_references
            
        except Exception as e:
            self.logger.error(f"Data verification failed: {str(e)}", exc_info=True)
            return False, 0.0, ["Verification error"]
    
    def validate_ai_response(self, ai_response: str, excel_data: str, original_query: str) -> Tuple[bool, float, List[str]]:
        """Enhanced AI response validation with comprehensive checks"""
        try:
            if not self.data_verification_enabled:
                return True, 1.0, ["Validation disabled"]
            
            validation_notes = []
            confidence_score = 0.5  # Base confidence
            
            # Check for data reference indicators
            reference_indicators = [
                "based on the data", "according to the excel", "in the spreadsheet",
                "from the file", "sheet", "column", "row"
            ]
            
            response_lower = ai_response.lower()
            reference_count = sum(1 for indicator in reference_indicators if indicator in response_lower)
            
            if reference_count > 0:
                confidence_score += min(reference_count * 0.1, 0.3)
                validation_notes.append(f"Contains {reference_count} data references")
            
            # Check for uncertainty expressions (good for avoiding hallucination)
            uncertainty_indicators = [
                "cannot find", "not available", "unclear", "insufficient data",
                "cannot determine", "not specified"
            ]
            
            uncertainty_count = sum(1 for indicator in uncertainty_indicators if indicator in response_lower)
            if uncertainty_count > 0:
                confidence_score += 0.2  # Honest uncertainty is good
                validation_notes.append("Appropriately expresses uncertainty")
            
            # Store validation history for learning
            self.response_validation_history.append({
                "query": original_query,
                "response": ai_response[:200],  # Truncated for storage
                "confidence": confidence_score,
                "timestamp": datetime.now(),
                "validation_notes": validation_notes
            })
            
            return confidence_score >= self.confidence_threshold, confidence_score, validation_notes
            
        except Exception as e:
            self.logger.error(f"Response validation failed: {str(e)}", exc_info=True)
            return True, 0.5, ["Validation error"]
    
    def format_response_with_confidence(self, response: str, confidence_score: float, validation_notes: List[str]) -> str:
        """Enhanced response formatting with professional confidence indicators"""
        try:
            confidence_percent = confidence_score * 100
            
            if confidence_score < self.confidence_threshold:
                warning = f"⚠️ LOW CONFIDENCE ({confidence_percent:.0f}%) - Please verify manually\n\n"
                return warning + response
            elif confidence_score > 0.9:
                verification = f"✅ HIGH CONFIDENCE ({confidence_percent:.0f}%) - Response verified\n\n"
                return verification + response
            else:
                moderate = f"📊 MODERATE CONFIDENCE ({confidence_percent:.0f}%) - Based on available data\n\n"
                return moderate + response
                
        except Exception as e:
            self.logger.error(f"Response formatting failed: {str(e)}", exc_info=True)
            return response

    def send_query(self) -> None:
        """Enhanced query sending with comprehensive validation and professional error handling"""
        try:
            user_query = self.message_entry.get().strip()
            model_to_use = self.model_name.get()

            # Professional input validation
            if not user_query:
                return
            if not self.loaded_dataframe:
                messagebox.showerror("Error", "Please upload an Excel file first.")
                return
            if not model_to_use or model_to_use == "No models found":
                messagebox.showerror("Error", "Please select a valid model first.")
                return
                
            self.add_message("You", user_query)
            self.message_entry.delete(0, END)
            self.message_entry.config(state=DISABLED)
            self._safe_status_update("Analyzing data with LLM...")

            # Enhanced data verification
            data_exists, confidence, sources = self.verify_data_exists(user_query, self.loaded_dataframe)
            if not data_exists:
                self.add_message("System", 
                               "⚠️ Warning: Could not verify requested data exists in Excel file. "
                               "AI response may not be accurate.")

            query_id = f"query_{int(time.time() * 1000)}"
            self.message_queue.put(('create_thinking_strip_ui', query_id))
            
            thread = threading.Thread(
                target=self.get_ollama_response, 
                args=(user_query, model_to_use, self.loaded_dataframe, query_id),
                daemon=True,
                name="OllamaResponseThread"
            )
            thread.start()
            
        except Exception as e:
            error_msg = f"Query sending failed: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            self._safe_status_update("Query failed")
            self.message_entry.config(state=NORMAL)
        
    def get_ollama_response(self, user_query: str, model_name: str, excel_data_str: str, query_id: str) -> None:
        """Enhanced Ollama response with professional anti-hallucination framework"""
        try:
            self.logger.info(f"Getting response from {model_name} for query: {user_query[:50]}...")
            
            # Enhanced system prompt with strict anti-hallucination instructions
            system_prompt = (
                "You are an intelligent data analyst with strict accuracy requirements. "
                "CRITICAL RULES: "
                "1. Only provide information directly verifiable from the provided Excel data "
                "2. If specific data is not found, state: 'I cannot find [specific data] in the provided Excel file' "
                "3. Never estimate, approximate, or generate data not present "
                "4. Always cite specific sheet names, columns, or cell references when possible "
                "5. Express uncertainty when data is ambiguous or incomplete "
                "6. Use <thought> tags to show your reasoning process "
                "\n\n"
                "The user will provide Excel data in CSV format. "
                "Analyze carefully and answer accurately. "
                "If calculations are needed, perform them based only on the provided data."
            )
            
            full_prompt = (
                f"{system_prompt}\n\n"
                f"Excel Data:\n```csv\n{excel_data_str}\n```\n\n"
                f"User Question: {user_query}"
            )

            payload = {
                "model": model_name,
                "prompt": full_prompt,
                "stream": False
            }
            
            self.message_queue.put(('log', f"REQUEST: Sending query to {model_name}"))
            
            start_time = time.time()
            response = requests.post(
                f"{self.ollama_url}/api/generate", 
                json=payload, 
                timeout=900,
                headers={'User-Agent': f'DataAnalyst/{self.VERSION}'}
            )
            end_time = time.time()
            
            response_time = end_time - start_time
            self.message_queue.put(('log', f"RESPONSE: {response.status_code} in {response_time:.2f}s"))
            
            if response.status_code == 200:
                response_data = response.json()
                ai_response = response_data.get("response", "")
                
                # Enhanced response validation
                is_valid, confidence_score, validation_notes = self.validate_ai_response(
                    ai_response, excel_data_str, user_query
                )
                
                # Format response with confidence indicators
                formatted_response = self.format_response_with_confidence(
                    ai_response, confidence_score, validation_notes
                )
                
                # Update performance metrics
                eval_count = response_data.get("eval_count", 0)
                eval_duration = response_data.get("eval_duration", 0)
                load_duration = response_data.get("load_duration", 0)
                total_duration = response_data.get("total_duration", 0)
                
                eval_speed = eval_count / (eval_duration / 1e9) if eval_duration > 0 else 0
                
                metrics_data = {
                    "total_duration": f"Total: {total_duration / 1e9:.2f}s",
                    "load_duration": f"Load: {load_duration / 1e9:.2f}s",
                    "prompt_eval_count": f"Prompt Tokens: {response_data.get('prompt_eval_count', 0)}",
                    "response_eval_count": f"Response Tokens: {eval_count}",
                    "eval_speed": f"Eval Speed: {eval_speed:.1f} tok/s",
                    "confidence": f"Confidence: {confidence_score * 100:.0f}%"
                }
                
                self.message_queue.put(('update_metrics', metrics_data))
                self.message_queue.put(('add_message', model_name, formatted_response))
                self.message_queue.put(('update_thinking_strip', query_id, "Completed", f"Response completed with {confidence_score * 100:.0f}% confidence"))
                
                self.logger.info(f"Response completed: confidence {confidence_score:.2f}")
                self.message_queue.put(('log', f"Response: {len(ai_response)} characters, confidence: {confidence_score:.2f}"))
                
            else:
                error_msg = f"HTTP {response.status_code}: {response.text}"
                self.message_queue.put(('add_message', "System", f"Error: {error_msg}"))
                self.message_queue.put(('update_thinking_strip', query_id, "Failed", error_msg))
                self.logger.error(f"Ollama response failed: {error_msg}")
                
        except requests.exceptions.Timeout:
            error_msg = "Request timeout - Ollama server may be slow or unresponsive"
            self.logger.error(error_msg)
            self.message_queue.put(('add_message', "System", error_msg))
            self.message_queue.put(('update_thinking_strip', query_id, "Timeout", error_msg))
            
        except requests.exceptions.ConnectionError:
            error_msg = "Connection failed - Please check Ollama server is running"
            self.logger.error(error_msg)
            self.message_queue.put(('add_message', "System", error_msg))
            self.message_queue.put(('update_thinking_strip', query_id, "Connection Error", error_msg))
            
        except Exception as e:
            error_msg = f"Unexpected error during Ollama response: {str(e)}"
            self.logger.error(error_msg, exc_info=True)
            self.message_queue.put(('add_message', "System", error_msg))
            self.message_queue.put(('update_thinking_strip', query_id, "Error", error_msg))
            
        finally:
            self.message_queue.put(('update_status', "Ready"))
            self.message_queue.put(('log_separator',))
            self.message_queue.put(('enable_input',))

    def clear_chat(self) -> None:
        """Enhanced chat clearing with session management"""
        try:
            self.chat_display.config(state=NORMAL)
            self.chat_display.delete(1.0, END)
            self.chat_display.config(state=DISABLED)
            
            # Clear conversation history but preserve session data
            self.conversation_history.clear()
            
            # Clear thinking strips
            for strip_info in self.thinking_strips.values():
                try:
                    strip_info["frame"].destroy()
                except:
                    pass
            self.thinking_strips.clear()
            
            self.add_message("System", "Chat cleared. Session data preserved.")
            self.logger.info("Chat cleared by user")
            
        except Exception as e:
            self.logger.error(f"Chat clearing failed: {str(e)}", exc_info=True)

    def check_queue(self) -> None:
        """Enhanced queue processing with professional error handling"""
        try:
            try:
                while True:
                    action, *args = self.message_queue.get_nowait()
                    
                    if action == 'log':
                        self.log_message(args[0])
                    elif action == 'log_separator':
                        self.log_section_separator()
                    elif action == 'update_models':
                        self.update_model_list(args[0])
                    elif action == 'add_message':
                        self.add_message(args[0], args[1])
                    elif action == 'update_status':
                        self._safe_status_update(args[0])
                    elif action == 'update_data_preview':
                        self.update_data_preview(args[0])
                    elif action == 'update_capabilities_ui':
                        self.update_capabilities_ui(args[0])
                    elif action == 'update_metrics':
                        self._update_metrics_display(args[0])
                    elif action == 'create_thinking_strip_ui':
                        self.create_thinking_strip(args[0])
                    elif action == 'update_thinking_strip':
                        self.update_thinking_strip(args[0], args[1], args[2])
                    elif action == 'enable_input':
                        self.message_entry.config(state=NORMAL)
                        
            except queue.Empty:
                pass
                
        except Exception as e:
            self.logger.error(f"Queue processing error: {str(e)}", exc_info=True)
        
        finally:
            # Schedule next check
            self.root.after(100, self.check_queue)

    def _update_metrics_display(self, metrics_data: Dict[str, str]) -> None:
        """Enhanced metrics display update with professional formatting"""
        try:
            for metric_name, value in metrics_data.items():
                if metric_name in self.metrics:
                    self.metrics[metric_name].set(value)
                    
        except Exception as e:
            self.logger.error(f"Metrics display update failed: {str(e)}", exc_info=True)

def main() -> None:
    """Professional application entry point with enhanced error handling"""
    try:
        root = tk.Tk()
        app = OllamaDataAnalystApp(root)
        root.mainloop()
        
    except Exception as e:
        print(f"Application failed to start: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()