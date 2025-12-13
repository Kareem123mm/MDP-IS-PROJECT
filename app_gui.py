"""
PROFESSIONAL MDP ROBOT NAVIGATION - ULTRA ENHANCED GUI
======================================================
Full-featured 4x4 grid world application with professional design,
smooth animations, and beautiful visual effects.

Author: Senior AI Engineer
Date: December 13, 2025
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.patches as patches
import matplotlib.animation as animation
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import numpy as np
import threading
import time

from mdp import HallwayMDP
from value_iteration import ValueIterationSolver
from simulation import Agent, Simulator


class ProfessionalMDPGUI:
    """
    Ultra Professional GUI Application for 4x4 Grid MDP
    
    Enhanced Features:
    - 4x4 Grid world with obstacles
    - Smooth animations with fade effects
    - Professional modern design
    - Real-time heatmaps
    - Interactive grid display
    - Beautiful color schemes
    - Progress indicators
    - Status animations
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Professional MDP Robot Navigation System - 4x4 Grid World")
        self.root.geometry("1650x980")
        self.root.configure(bg='#1E1E2E')
        
        # Center window on screen
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 1650) // 2
        y = (screen_height - 980) // 2
        self.root.geometry(f"1650x980+{x}+{y}")
        
        # Styling
        self.setup_styles()
        
        # Application state
        self.mdp = None
        self.solver = None
        self.V = None
        self.policy = None
        self.agent = None
        self.simulator = None
        self.is_running = False
        self.animation_active = False
        
        # Animation
        self.anim = None
        self.current_trajectory = []
        self.trajectory_index = 0
        
        # Colors - Professional Dark Theme
        self.colors = {
            'bg_dark': '#1E1E2E',
            'bg_light': '#2B2D42',
            'primary': '#4A90E2',
            'success': '#2ECC71',
            'danger': '#E74C3C',
            'warning': '#F39C12',
            'info': '#3498DB',
            'robot': '#FF6B6B',
            'goal': '#2ECC71',
            'obstacle': '#95A5A6',
            'free': '#ECF0F1',
            'text_light': '#ECF0F1',
            'text_dark': '#2C3E50',
            'accent': '#9B59B6',
            'highlight': '#1ABC9C'
        }
        
        self.setup_ui()
        
    def setup_styles(self):
        """Setup ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure notebook style
        style.configure('TNotebook', background='#1E1E2E', borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background='#2B2D42',
                       foreground='#ECF0F1',
                       padding=[20, 10],
                       font=('Arial', 11, 'bold'))
        style.map('TNotebook.Tab',
                 background=[('selected', '#4A90E2')],
                 foreground=[('selected', 'white')])
        
    def setup_ui(self):
        """Setup the complete professional user interface"""
        
        # ===== HEADER with Gradient Effect =====
        header = tk.Frame(self.root, bg='#4A90E2', height=90)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)
        
        title_frame = tk.Frame(header, bg='#4A90E2')
        title_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        title = tk.Label(title_frame, 
                        text="PROFESSIONAL MDP ROBOT NAVIGATION",
                        font=('Arial', 26, 'bold'), 
                        bg='#4A90E2',
                        fg='white')
        title.pack(pady=(5, 2))
        
        subtitle = tk.Label(title_frame,
                           text="4x4 Grid World | Value Iteration | Real-time Visualization",
                           font=('Arial', 11), 
                           bg='#4A90E2',
                           fg='#ECF0F1')
        subtitle.pack()
        
        # ===== MAIN CONTAINER =====
        main_container = tk.Frame(self.root, bg=self.colors['bg_dark'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # LEFT PANEL - Controls (Enhanced)
        left_panel = tk.Frame(main_container, bg=self.colors['bg_light'], width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        self.setup_enhanced_control_panel(left_panel)
        
        # RIGHT PANEL - Visualizations (Enhanced)
        right_panel = tk.Frame(main_container, bg=self.colors['bg_dark'])
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.setup_enhanced_visualization_panel(right_panel)
        
    def setup_enhanced_control_panel(self, parent):
        """Setup enhanced control panel with modern design"""
        
        # Scrollable frame
        canvas = tk.Canvas(parent, bg=self.colors['bg_light'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.colors['bg_light'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=380)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Mousewheel scrolling support
        def on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        def bind_mousewheel(event):
            canvas.bind_all("<MouseWheel>", on_mousewheel)
        
        def unbind_mousewheel(event):
            canvas.unbind_all("<MouseWheel>")
        
        canvas.bind('<Enter>', bind_mousewheel)
        canvas.bind('<Leave>', unbind_mousewheel)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Title with icon
        title_frame = tk.Frame(scrollable_frame, bg=self.colors['bg_light'])
        title_frame.pack(pady=12)
        
        title = tk.Label(title_frame, text="[CONTROL CENTER]", 
                        font=('Arial', 16, 'bold'),
                        bg=self.colors['bg_light'], fg=self.colors['text_light'])
        title.pack()
        
        # Separator
        sep = tk.Frame(scrollable_frame, height=2, bg=self.colors['primary'])
        sep.pack(fill=tk.X, padx=20, pady=8)
        
        # ===== MDP PARAMETERS =====
        params_frame = self.create_section_frame(scrollable_frame, "[MDP PARAMETERS]")
        
        # Gamma
        self.create_slider(params_frame, "Discount Factor (γ):", 
                          0.1, 0.99, 0.9, 'gamma_var')
        
        # Success Probability  
        self.create_slider(params_frame, "Success Probability:", 
                          0.5, 1.0, 0.8, 'noise_var')
        
        # Epsilon
        epsilon_frame = tk.Frame(params_frame, bg=self.colors['bg_light'])
        epsilon_frame.pack(fill=tk.X, pady=8)
        
        tk.Label(epsilon_frame, text="Convergence Threshold (ε):", 
                font=('Arial', 10, 'bold'),
                bg=self.colors['bg_light'], fg=self.colors['text_light']).pack(anchor='w')
        
        self.epsilon_var = tk.StringVar(value="1e-6")
        epsilon_entry = tk.Entry(epsilon_frame, textvariable=self.epsilon_var, 
                                width=20, font=('Consolas', 10),
                                bg='#34495E', fg='white', insertbackground='white',
                                relief=tk.FLAT, bd=5)
        epsilon_entry.pack(anchor='w', pady=5)
        
        # ===== ALGORITHM CONTROL =====
        algo_frame = self.create_section_frame(scrollable_frame, "[ALGORITHM CONTROL]")
        
        # Run Button - Enhanced
        self.run_btn = tk.Button(algo_frame, 
                                 text=">> RUN VALUE ITERATION",
                                 command=self.run_algorithm, 
                                 font=('Arial', 11, 'bold'),
                                 bg=self.colors['success'], 
                                 fg='white',
                                 activebackground='#27AE60',
                                 cursor='hand2',
                                 relief=tk.FLAT,
                                 height=2,
                                 bd=0)
        self.run_btn.pack(fill=tk.X, pady=8, padx=5)
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(algo_frame, 
                                           variable=self.progress_var,
                                           mode='indeterminate',
                                           length=300)
        
        # ===== SIMULATION CONTROL =====
        sim_frame = self.create_section_frame(scrollable_frame, "[SIMULATION CONTROL]")
        
        # Start State Selection - Enhanced
        tk.Label(sim_frame, text="Select Starting State:", 
                font=('Arial', 11, 'bold'),
                bg=self.colors['bg_light'], 
                fg=self.colors['text_light']).pack(anchor='w', pady=5)
        
        # Grid of radio buttons for start states
        state_grid = tk.Frame(sim_frame, bg=self.colors['bg_light'])
        state_grid.pack(fill=tk.X, pady=10)
        
        self.start_state_var = tk.IntVar(value=0)
        valid_starts = [0, 1, 2, 3, 4, 7, 8, 11, 12, 13, 14]  # Exclude obstacles
        
        for idx, state in enumerate(valid_starts[:8]):  # Show first 8 options
            btn = tk.Radiobutton(state_grid, 
                                text=f"[{state}]", 
                                variable=self.start_state_var,
                                value=state, 
                                font=('Arial', 9, 'bold'),
                                bg=self.colors['bg_light'],
                                fg=self.colors['text_light'],
                                selectcolor=self.colors['primary'],
                                activebackground=self.colors['bg_light'])
            btn.grid(row=idx//4, column=idx%4, padx=5, pady=5)
        
        # Simulate Button - Enhanced
        self.simulate_btn = tk.Button(sim_frame, 
                                      text=">> START SIMULATION",
                                      command=self.run_simulation, 
                                      font=('Arial', 11, 'bold'),
                                      bg=self.colors['primary'], 
                                      fg='white',
                                      activebackground='#357ABD',
                                      cursor='hand2',
                                      relief=tk.FLAT,
                                      height=2,
                                      bd=0,
                                      state=tk.DISABLED)
        self.simulate_btn.pack(fill=tk.X, pady=8, padx=5)
        
        # Stop Button
        self.stop_btn = tk.Button(sim_frame, 
                                  text="[X] STOP ANIMATION",
                                  command=self.stop_animation, 
                                  font=('Arial', 11, 'bold'),
                                  bg=self.colors['danger'], 
                                  fg='white',
                                  activebackground='#C0392B',
                                  cursor='hand2',
                                  relief=tk.FLAT,
                                  bd=0,
                                  state=tk.DISABLED)
        self.stop_btn.pack(fill=tk.X, pady=5, padx=5)
        
        # ===== RESULTS PANEL =====
        results_frame = self.create_section_frame(scrollable_frame, "[LIVE RESULTS]")
        
        # Results Text with custom styling
        self.results_text = scrolledtext.ScrolledText(results_frame, 
                                                      height=18, 
                                                      font=('Consolas', 9),
                                                      bg='#1E1E2E', 
                                                      fg='#00FF00',
                                                      wrap=tk.WORD,
                                                      relief=tk.FLAT,
                                                      bd=5,
                                                      insertbackground='#00FF00')
        self.results_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Initial message
        self.log_result("╔═══════════════════════════════════════╗")
        self.log_result("║  PROFESSIONAL MDP NAVIGATION SYSTEM  ║")
        self.log_result("╚═══════════════════════════════════════╝")
        self.log_result("")
        self.log_result(">> System Ready")
        self.log_result(">> Configure parameters and run algorithm")
        self.log_result("")
        
        # Status Bar - Enhanced
        status_frame = tk.Frame(scrollable_frame, bg=self.colors['primary'], height=40)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=(10, 0))
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(status_frame, 
                                     text="[READY] System initialized", 
                                     font=('Arial', 10, 'bold'),
                                     bg=self.colors['primary'], 
                                     fg='white',
                                     anchor='w', 
                                     padx=15)
        self.status_label.pack(fill=tk.BOTH, expand=True)
        
    def create_section_frame(self, parent, title):
        """Create a styled section frame"""
        frame = tk.LabelFrame(parent, 
                             text=title, 
                             font=('Arial', 12, 'bold'),
                             bg=self.colors['bg_light'], 
                             fg=self.colors['text_light'],
                             relief=tk.FLAT,
                             bd=2,
                             padx=15, 
                             pady=12)
        frame.pack(fill=tk.X, padx=15, pady=10)
        return frame
        
    def create_slider(self, parent, label, from_, to, default, var_name):
        """Create a styled slider"""
        frame = tk.Frame(parent, bg=self.colors['bg_light'])
        frame.pack(fill=tk.X, pady=8)
        
        # Label
        label_widget = tk.Label(frame, text=label, font=('Arial', 10, 'bold'),
                               bg=self.colors['bg_light'], fg=self.colors['text_light'])
        label_widget.pack(anchor='w')
        
        # Value display
        value_frame = tk.Frame(frame, bg=self.colors['bg_light'])
        value_frame.pack(fill=tk.X)
        
        var = tk.DoubleVar(value=default)
        setattr(self, var_name, var)
        
        value_label = tk.Label(value_frame, text=f"{default:.2f}", 
                              font=('Consolas', 10, 'bold'),
                              bg='#34495E', fg='#00FF00',
                              width=8, relief=tk.FLAT, bd=2)
        value_label.pack(side=tk.RIGHT)
        
        # Slider
        scale = tk.Scale(frame, from_=from_, to=to, resolution=0.01 if to < 2 else 0.05,
                        orient=tk.HORIZONTAL, variable=var,
                        bg=self.colors['bg_light'], fg=self.colors['text_light'],
                        activebackground=self.colors['primary'],
                        highlightthickness=0, length=280, width=15,
                        troughcolor='#34495E', sliderlength=20,
                        command=lambda v: value_label.config(text=f"{float(v):.2f}"))
        scale.pack(fill=tk.X, pady=5)
        
    def setup_enhanced_visualization_panel(self, parent):
        """Setup enhanced visualization panel"""
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Tab 1: Grid World
        self.grid_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.grid_tab, text='🗺️  Grid World')
        
        # Tab 2: Value Function
        self.value_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.value_tab, text='📈  Value Function')
        
        # Tab 3: Policy
        self.policy_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.policy_tab, text='[POLICY MAP]')
        
        # Tab 4: Heatmap
        self.heatmap_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.heatmap_tab, text='🔥  Value Heatmap')
        
        # Tab 5: Statistics
        self.stats_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.stats_tab, text='[STATISTICS]')
        
        # Setup each tab
        self.setup_grid_viz()
        self.setup_value_viz()
        self.setup_policy_viz()
        self.setup_heatmap_viz()
        self.setup_stats_viz()
        
    def setup_grid_viz(self):
        """Setup enhanced grid visualization"""
        self.grid_fig = Figure(figsize=(10, 8.5), facecolor='white', dpi=100)
        self.grid_ax = self.grid_fig.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.grid_fig, self.grid_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.draw_initial_grid()
        
    def draw_initial_grid(self):
        """Draw initial 4x4 grid"""
        self.grid_ax.clear()
        self.grid_ax.set_xlim(-0.5, 3.5)
        self.grid_ax.set_ylim(-0.5, 3.5)
        self.grid_ax.set_aspect('equal')
        self.grid_ax.axis('off')
        self.grid_ax.set_title("4x4 Grid World - Robot Navigation Environment", 
                              fontsize=16, fontweight='bold', pad=20)
        
        # Draw grid cells
        mdp = HallwayMDP()  # Temporary for visualization
        for row in range(4):
            for col in range(4):
                state = row * 4 + col
                x, y = col, 3 - row  # Flip y for proper display
                
                if state == 15:  # Goal
                    color = self.colors['goal']
                    label = 'GOAL\n[*]'
                    alpha = 0.8
                elif state in [5, 6, 9, 10]:  # Obstacles
                    color = self.colors['obstacle']
                    label = 'OBS\n[X]'
                    alpha = 0.6
                else:
                    color = self.colors['free']
                    label = f'[{state}]'
                    alpha = 0.4
                
                # Draw cell with shadow effect
                shadow = FancyBboxPatch((x-0.42, y-0.42), 0.84, 0.84,
                                       boxstyle="round,pad=0.05",
                                       facecolor='gray', alpha=0.2)
                self.grid_ax.add_patch(shadow)
                
                rect = FancyBboxPatch((x-0.4, y-0.4), 0.8, 0.8,
                                     boxstyle="round,pad=0.05",
                                     linewidth=2, edgecolor='#34495E',
                                     facecolor=color, alpha=alpha)
                self.grid_ax.add_patch(rect)
                
                self.grid_ax.text(x, y, label, ha='center', va='center',
                                 fontsize=11, fontweight='bold', color='#2C3E50')
        
        # Add legend
        legend_text = ">> Configure parameters and run Value Iteration to start!"
        self.grid_ax.text(1.5, -0.3, legend_text, ha='center', fontsize=11,
                         bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
        
        self.grid_fig.tight_layout()
        self.grid_fig.canvas.draw()
        
    def setup_value_viz(self):
        """Setup value function 3D visualization"""
        self.value_fig = Figure(figsize=(10, 8), facecolor='white', dpi=100)
        self.value_ax = self.value_fig.add_subplot(111, projection='3d')
        
        canvas = FigureCanvasTkAgg(self.value_fig, self.value_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.value_ax.set_title("Value Function V(s) - 3D View", 
                               fontsize=14, fontweight='bold')
        
    def setup_policy_viz(self):
        """Setup policy visualization"""
        self.policy_fig = Figure(figsize=(10, 8), facecolor='white', dpi=100)
        self.policy_ax = self.policy_fig.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.policy_fig, self.policy_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def setup_heatmap_viz(self):
        """Setup value heatmap"""
        self.heatmap_fig = Figure(figsize=(10, 8), facecolor='white', dpi=100)
        self.heatmap_ax = self.heatmap_fig.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.heatmap_fig, self.heatmap_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def setup_stats_viz(self):
        """Setup statistics"""
        self.stats_fig = Figure(figsize=(10, 8), facecolor='white', dpi=100)
        self.stats_ax = self.stats_fig.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.stats_fig, self.stats_tab)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.stats_ax.axis('off')
        
    def run_algorithm(self):
        """Run Value Iteration algorithm"""
        try:
            self.run_btn.config(state=tk.DISABLED, text="[COMPUTING...]")
            self.progress_bar.pack(fill=tk.X, pady=5, padx=5)
            self.progress_bar.start(10)
            self.status_label.config(text="[RUNNING] Value Iteration in progress...", 
                                    bg=self.colors['warning'])
            
            self.results_text.delete(1.0, tk.END)
            self.log_result("╔════════════════════════════════════════╗")
            self.log_result("║   VALUE ITERATION - STARTING...       ║")
            self.log_result("╚════════════════════════════════════════╝")
            self.log_result("")
            
            gamma = self.gamma_var.get()
            noise = self.noise_var.get()
            epsilon = float(self.epsilon_var.get())
            
            self.log_result(f">> Parameters:")
            self.log_result(f"   * Discount Factor (gamma) = {gamma}")
            self.log_result(f"   * Success Probability = {noise}")
            self.log_result(f"   * Convergence (epsilon) = {epsilon}")
            self.log_result("")
            
            def compute():
                self.mdp = HallwayMDP(success_prob=noise)
                self.solver = ValueIterationSolver(self.mdp, gamma=gamma, epsilon=epsilon)
                self.V, self.policy = self.solver.run()
                self.root.after(0, self.on_algorithm_complete)
            
            thread = threading.Thread(target=compute, daemon=True)
            thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Algorithm failed: {str(e)}")
            self.run_btn.config(state=tk.NORMAL, text=">> RUN VALUE ITERATION")
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
            
    def on_algorithm_complete(self):
        """Called when algorithm completes"""
        try:
            self.progress_bar.stop()
            self.progress_bar.pack_forget()
            
            self.log_result(">> CONVERGENCE ACHIEVED!")
            self.log_result(f"   Iterations: {self.solver.iteration_count}")
            self.log_result("")
            self.log_result(">> VALUE FUNCTION V(s):")
            
            # Show top 8 values
            for s in range(min(8, len(self.V))):
                if not self.mdp.is_obstacle(s):
                    self.log_result(f"   V({s:2d}) = {self.V[s]:8.4f}")
            self.log_result("   ...")
            self.log_result(f"   V(15) = {self.V[15]:8.4f} [GOAL]")
            self.log_result("")
            
            # Update all visualizations
            self.update_all_visualizations()
            
            # Enable simulation
            self.simulate_btn.config(state=tk.NORMAL)
            self.agent = Agent(self.mdp, self.policy)
            self.simulator = Simulator(self.mdp, self.agent)
            
            self.run_btn.config(state=tk.NORMAL, text=">> RUN VALUE ITERATION")
            self.status_label.config(text="[READY] System ready to simulate", bg=self.colors['success'])
            
            self.log_result(">> System ready for simulation!")
            self.log_result("="*40)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process results: {str(e)}")
            
    def update_all_visualizations(self):
        """Update all visualization tabs"""
        self.update_grid_with_policy()
        self.update_value_viz_3d()
        self.update_policy_viz()
        self.update_heatmap()
        self.update_stats_viz()
        
    def update_grid_with_policy(self):
        """Update grid with policy arrows"""
        self.grid_ax.clear()
        self.grid_ax.set_xlim(-0.5, 3.5)
        self.grid_ax.set_ylim(-0.5, 3.5)
        self.grid_ax.set_aspect('equal')
        self.grid_ax.axis('off')
        self.grid_ax.set_title("4x4 Grid World - Optimal Policy", 
                              fontsize=16, fontweight='bold', pad=20)
        
        # Draw grid with policy
        for row in range(4):
            for col in range(4):
                state = row * 4 + col
                x, y = col, 3 - row
                
                if state == 15:
                    color = self.colors['goal']
                    label = 'GOAL\n[*]'
                    alpha = 0.9
                elif state in [5, 6, 9, 10]:
                    color = self.colors['obstacle']
                    label = 'OBS\n[X]'
                    alpha = 0.6
                else:
                    color = self.colors['free']
                    # Normalize value for color intensity
                    val_norm = (self.V[state] - min(self.V.values())) / (max(self.V.values()) - min(self.V.values()) + 0.001)
                    color = plt.cm.viridis(val_norm)
                    label = f"{self.V[state]:.1f}"
                    alpha = 0.7
                
                rect = FancyBboxPatch((x-0.4, y-0.4), 0.8, 0.8,
                                     boxstyle="round,pad=0.05",
                                     linewidth=2, edgecolor='#34495E',
                                     facecolor=color, alpha=alpha)
                self.grid_ax.add_patch(rect)
                
                self.grid_ax.text(x, y, label, ha='center', va='center',
                                 fontsize=10, fontweight='bold')
                
                # Draw policy arrows
                if state not in [15] and state not in [5, 6, 9, 10]:
                    action = self.policy.get(state)
                    if action:
                        dx, dy = 0, 0
                        if action == 'RIGHT': dx = 0.25
                        elif action == 'LEFT': dx = -0.25
                        elif action == 'UP': dy = 0.25
                        elif action == 'DOWN': dy = -0.25
                        
                        arrow = FancyArrowPatch((x, y), (x+dx, y+dy),
                                              arrowstyle='->', mutation_scale=25,
                                              color='red', linewidth=3)
                        self.grid_ax.add_patch(arrow)
        
        self.grid_fig.tight_layout()
        self.grid_fig.canvas.draw()
        
    def update_value_viz_3d(self):
        """Update 3D value function visualization"""
        self.value_ax.clear()
        
        # Prepare data
        states = []
        values = []
        for s in range(16):
            if s not in [5, 6, 9, 10]:  # Exclude obstacles
                row, col = s // 4, s % 4
                states.append((col, row))
                values.append(self.V[s])
        
        xs = [s[0] for s in states]
        ys = [s[1] for s in states]
        
        # Create 3D bars
        self.value_ax.bar3d(xs, ys, np.zeros(len(values)), 0.8, 0.8, values,
                           color=plt.cm.viridis(np.linspace(0, 1, len(values))),
                           alpha=0.8)
        
        self.value_ax.set_xlabel('Column', fontweight='bold')
        self.value_ax.set_ylabel('Row', fontweight='bold')
        self.value_ax.set_zlabel('Value V(s)', fontweight='bold')
        self.value_ax.set_title('Value Function - 3D Visualization', 
                               fontsize=14, fontweight='bold')
        
        self.value_fig.tight_layout()
        self.value_fig.canvas.draw()
        
    def update_policy_viz(self):
        """Update policy visualization"""
        self.policy_ax.clear()
        self.policy_ax.set_xlim(-0.5, 3.5)
        self.policy_ax.set_ylim(-0.5, 3.5)
        self.policy_ax.set_aspect('equal')
        self.policy_ax.axis('off')
        self.policy_ax.set_title('Optimal Policy - Action Map', 
                                fontsize=14, fontweight='bold', pad=20)
        
        # Similar to grid but focused on policy
        for row in range(4):
            for col in range(4):
                state = row * 4 + col
                x, y = col, 3 - row
                
                if state in [5, 6, 9, 10]:
                    continue
                    
                color = '#ECF0F1' if state != 15 else self.colors['goal']
                rect = FancyBboxPatch((x-0.45, y-0.45), 0.9, 0.9,
                                     boxstyle="round,pad=0.05",
                                     linewidth=2, edgecolor='#2C3E50',
                                     facecolor=color, alpha=0.5)
                self.policy_ax.add_patch(rect)
                
                if state != 15:
                    action = self.policy.get(state, '')
                    arrow_map = {'UP': '↑', 'DOWN': '↓', 'LEFT': '←', 'RIGHT': '→'}
                    label = arrow_map.get(action, '?')
                    self.policy_ax.text(x, y, label, ha='center', va='center',
                                       fontsize=24, fontweight='bold', color='#E74C3C')
                else:
                    self.policy_ax.text(x, y, '[*]', ha='center', va='center', fontsize=20, fontweight='bold', color='#27AE60')
        
        self.policy_fig.tight_layout()
        self.policy_fig.canvas.draw()
        
    def update_heatmap(self):
        """Update value heatmap"""
        self.heatmap_ax.clear()
        
        # Create 4x4 grid
        grid = np.zeros((4, 4))
        for row in range(4):
            for col in range(4):
                state = row * 4 + col
                if state in [5, 6, 9, 10]:
                    grid[row, col] = np.nan
                else:
                    grid[row, col] = self.V[state]
        
        # Plot heatmap
        im = self.heatmap_ax.imshow(grid, cmap='RdYlGn', aspect='auto')
        self.heatmap_fig.colorbar(im, ax=self.heatmap_ax, label='State Value')
        
        # Annotate
        for row in range(4):
            for col in range(4):
                state = row * 4 + col
                if state not in [5, 6, 9, 10]:
                    text = self.heatmap_ax.text(col, row, f'{self.V[state]:.1f}',
                                               ha="center", va="center", 
                                               color="black", fontweight='bold')
        
        self.heatmap_ax.set_xticks(range(4))
        self.heatmap_ax.set_yticks(range(4))
        self.heatmap_ax.set_xlabel('Column', fontweight='bold')
        self.heatmap_ax.set_ylabel('Row', fontweight='bold')
        self.heatmap_ax.set_title('Value Function Heatmap', 
                                 fontsize=14, fontweight='bold')
        
        self.heatmap_fig.tight_layout()
        self.heatmap_fig.canvas.draw()
        
    def update_stats_viz(self):
        """Update statistics display"""
        self.stats_ax.clear()
        self.stats_ax.axis('off')
        
        # Count non-obstacle states
        valid_states = [s for s in range(16) if s not in [5, 6, 9, 10]]
        avg_value = np.mean([self.V[s] for s in valid_states])
        
        stats_text = f"""
╔═══════════════════════════════════════════════════════╗
║           ALGORITHM STATISTICS                        ║
╠═══════════════════════════════════════════════════════╣
║                                                       ║
║  Algorithm:         Value Iteration                  ║
║  Grid Size:         4x4 (16 states)                  ║
║  Obstacles:         4 (center block)                 ║
║  Valid States:      {len(valid_states):<2d}                              ║
║  Iterations:        {self.solver.iteration_count:<5d}                            ║
║  Discount (γ):      {self.gamma_var.get():.2f}                             ║
║  Success Prob:      {self.noise_var.get():.2f}                             ║
║  Convergence (ε):   {float(self.epsilon_var.get()):.2e}                       ║
║                                                       ║
╠═══════════════════════════════════════════════════════╣
║           VALUE STATISTICS                            ║
╠═══════════════════════════════════════════════════════╣
║                                                       ║
║  Max Value:         {max(self.V.values()):8.2f}                       ║
║  Min Value:         {min([self.V[s] for s in valid_states]):8.2f}                       ║
║  Average Value:     {avg_value:8.2f}                       ║
║  Goal Value:        {self.V[15]:8.2f}                       ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝
        """
        
        self.stats_ax.text(0.5, 0.5, stats_text, ha='center', va='center',
                          fontsize=11, family='monospace',
                          bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9))
        
        self.stats_fig.tight_layout()
        self.stats_fig.canvas.draw()
        
    def run_simulation(self):
        """Run robot simulation with smooth animation"""
        try:
            start_state = self.start_state_var.get()
            
            if start_state in [5, 6, 9, 10]:
                messagebox.showwarning("Invalid Start", "Cannot start from obstacle!")
                return
            
            self.log_result("")
            self.log_result("="*40)
            self.log_result(f">> SIMULATION START - State {start_state}")
            self.log_result("="*40)
            
            result = self.simulator.run_episode(start_state)
            
            self.log_result(f">> Path: {' -> '.join(map(str, result['path']))}")
            self.log_result(f">> Steps: {result['steps']}")
            self.log_result(f">> Total Reward: {result['reward']:.2f}")
            self.log_result("")
            
            self.current_trajectory = result['path']
            self.animate_robot_smooth()
            
            self.status_label.config(text=f"[SIMULATING] Robot starting from State {start_state}",
                                    bg=self.colors['info'])
            
        except Exception as e:
            messagebox.showerror("Error", f"Simulation failed: {str(e)}")
            
    def animate_robot_smooth(self):
        """Animate robot with smooth transitions"""
        # Properly cleanup previous animation
        if self.anim is not None:
            try:
                self.anim.event_source.stop()
                self.anim = None
            except:
                pass
        
        self.trajectory_index = 0
        self.animation_active = True
        self.stop_btn.config(state=tk.NORMAL)
        self.simulate_btn.config(state=tk.DISABLED)
        
        def update_frame(frame):
            if not self.animation_active or frame >= len(self.current_trajectory):
                self.stop_animation()
                return
            
            self.grid_ax.clear()
            self.grid_ax.set_xlim(-0.5, 3.5)
            self.grid_ax.set_ylim(-0.5, 3.5)
            self.grid_ax.set_aspect('equal')
            self.grid_ax.axis('off')
            
            current_state = self.current_trajectory[frame]
            current_row, current_col = current_state // 4, current_state % 4
            x, y = current_col, 3 - current_row
            
            title = f'[ROBOT NAVIGATION] Step {frame}/{len(self.current_trajectory)-1}'
            self.grid_ax.set_title(title, fontsize=15, fontweight='bold', pad=20)
            
            # Draw grid
            for row in range(4):
                for col in range(4):
                    state = row * 4 + col
                    gx, gy = col, 3 - row
                    
                    if state == 15:
                        color = self.colors['goal']
                        alpha = 0.9
                    elif state in [5, 6, 9, 10]:
                        color = self.colors['obstacle']
                        alpha = 0.6
                    else:
                        color = self.colors['free']
                        alpha = 0.4
                    
                    rect = FancyBboxPatch((gx-0.4, gy-0.4), 0.8, 0.8,
                                         boxstyle="round,pad=0.05",
                                         linewidth=2, edgecolor='#34495E',
                                         facecolor=color, alpha=alpha)
                    self.grid_ax.add_patch(rect)
                    
                    if state == 15:
                        self.grid_ax.text(gx, gy, '[*]', ha='center', va='center', fontsize=18, fontweight='bold', color='#27AE60')
                    elif state in [5, 6, 9, 10]:
                        self.grid_ax.text(gx, gy, '[X]', ha='center', va='center', fontsize=16, fontweight='bold', color='#95A5A6')
            
            # Draw trail with fading effect
            if frame > 0:
                for i in range(frame):
                    trail_state = self.current_trajectory[i]
                    trail_row, trail_col = trail_state // 4, trail_state % 4
                    tx, ty = trail_col, 3 - trail_row
                    alpha = 0.3 + 0.4 * (i / frame)  # Fading effect
                    self.grid_ax.plot([tx], [ty], 'o',
                                     color=self.colors['warning'], 
                                     alpha=alpha, markersize=15)
            
            # Draw robot with glow effect
            robot_glow = Circle((x, y), 0.45, facecolor=self.colors['robot'], 
                               alpha=0.3, zorder=5)
            self.grid_ax.add_patch(robot_glow)
            
            robot = Circle((x, y), 0.35, facecolor=self.colors['robot'],
                          edgecolor='darkred', linewidth=3, zorder=10)
            self.grid_ax.add_patch(robot)
            
            self.grid_ax.text(x, y, '[R]', ha='center', va='center',
                             fontsize=16, fontweight='bold', color='white', zorder=15)
            
            # Progress bar
            progress = frame / (len(self.current_trajectory) - 1) if len(self.current_trajectory) > 1 else 1
            self.grid_ax.barh(-0.35, progress * 4, height=0.15, left=-0.5,
                             color=self.colors['success'], alpha=0.7)
            self.grid_ax.text(1.5, -0.35, f'Progress: {int(progress*100)}%',
                             ha='center', va='center', fontsize=10, fontweight='bold')
            
            self.grid_fig.tight_layout()
            self.grid_fig.canvas.draw()
            
            # Auto-stop when animation completes
            if frame == len(self.current_trajectory) - 1:
                self.root.after(800, self.stop_animation)
        
        # Slower animation for better viewing (600ms per frame)
        self.anim = animation.FuncAnimation(self.grid_fig, update_frame,
                                           frames=len(self.current_trajectory),
                                           interval=600, repeat=False)
        
    def stop_animation(self):
        """Stop animation"""
        self.animation_active = False
        if self.anim is not None:
            try:
                self.anim.event_source.stop()
                self.anim = None
            except:
                pass
        self.stop_btn.config(state=tk.DISABLED)
        self.simulate_btn.config(state=tk.NORMAL)
        self.status_label.config(text="[COMPLETE] Simulation finished", 
                                bg=self.colors['success'])
        
        self.log_result(">> Simulation Complete!")
        self.log_result("="*40)
        
    def log_result(self, text):
        """Log text to results panel"""
        self.results_text.insert(tk.END, text + "\n")
        self.results_text.see(tk.END)
        self.root.update()


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = ProfessionalMDPGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()
