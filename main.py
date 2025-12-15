import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

class EMWaveCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Electromagnetic Wave Propagation Visualizer")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Speed of light in m/s
        # self.c = 299792458
        self.c = 3e8
        
        # Frequency bands with their properties
        self.bands = {
            "VLF": (3e3, 30e3, "Very Low Frequency", "Ground wave propagation"),
            "LF": (30e3, 300e3, "Low Frequency", "Ground wave, some skywave"),
            "MF": (300e3, 3e6, "Medium Frequency", "Ground wave, skywave at night"),
            "HF": (3e6, 30e6, "High Frequency", "Skywave (ionospheric reflection)"), 
            "VHF": (30e6, 300e6, "Very High Frequency", "Line-of-sight, some tropospheric scatter"),
            "UHF": (300e6, 3e9, "Ultra High Frequency", "Line-of-sight, some diffraction"),
            "Microwave": (3e9, 300e9, "Microwave", "Line-of-sight, satellite communication")
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="Electromagnetic Wave Propagation Visualizer",
            font=("Arial", 20, "bold"),
            bg='#2c3e50',
            fg='white',
            pady=15
        )
        title_label.pack(fill=tk.X)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        # Left panel for input and info
        left_panel = tk.Frame(main_frame, bg='#f0f0f0')
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Input section
        input_frame = tk.LabelFrame(
            left_panel,
            text="Frequency Input",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Frequency input
        tk.Label(
            input_frame,
            text="Enter Frequency:",
            font=("Arial", 11),
            bg='#f0f0f0'
        ).grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.freq_var = tk.StringVar(value="100e6")
        freq_entry = tk.Entry(
            input_frame,
            textvariable=self.freq_var,
            font=("Arial", 11),
            width=20
        )
        freq_entry.grid(row=0, column=1, padx=10, pady=5)
        
        # Unit selection
        tk.Label(
            input_frame,
            text="Unit:",
            font=("Arial", 11),
            bg='#f0f0f0'
        ).grid(row=0, column=2, padx=(20, 5), pady=5)
        
        self.unit_var = tk.StringVar(value="Hz")
        unit_combo = ttk.Combobox(
            input_frame,
            textvariable=self.unit_var,
            values=["Hz", "kHz", "MHz", "GHz"],
            state="readonly",
            width=8
        )
        unit_combo.grid(row=0, column=3, pady=5)
        
        # Calculate button
        calculate_btn = tk.Button(
            input_frame,
            text="Calculate & Visualize",
            command=self.calculate_and_visualize,
            bg='#3498db',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        )
        calculate_btn.grid(row=1, column=0, columnspan=4, pady=15)
        
        # Results section
        results_frame = tk.LabelFrame(
            left_panel,
            text="Results",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            padx=15,
            pady=15
        )
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results labels
        results_text = tk.Text(
            results_frame,
            height=12,
            width=40,
            font=("Courier", 10),
            bg='#ecf0f1',
            relief=tk.FLAT
        )
        results_text.pack(fill=tk.BOTH, expand=True)
        self.results_text = results_text
        
        # Right panel for visualization
        right_panel = tk.Frame(main_frame, bg='white')
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Visualization frame
        viz_frame = tk.LabelFrame(
            right_panel,
            text="Visualization",
            font=("Arial", 12, "bold"),
            bg='white',
            padx=15,
            pady=15
        )
        viz_frame.pack(fill=tk.BOTH, expand=True)
        
        # Matplotlib figure
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(6, 8))
        self.fig.patch.set_facecolor('#ecf0f1')
        self.ax1.set_facecolor('#ffffff')
        self.ax2.set_facecolor('#ffffff')
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=viz_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Frequency band info at the bottom
        info_frame = tk.Frame(self.root, bg='#2c3e50')
        info_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        tk.Label(
            info_frame,
            text="Frequency Bands: ",
            font=("Arial", 10, "bold"),
            bg='#2c3e50',
            fg='white'
        ).pack(side=tk.LEFT, padx=10, pady=5)
        
        bands_info = []
        for band, (low, high, name, _) in self.bands.items():
            bands_info.append(f"{band}: {self.format_frequency(low)} - {self.format_frequency(high)}")
        
        tk.Label(
            info_frame,
            text=" | ".join(bands_info),
            font=("Arial", 9),
            bg='#2c3e50',
            fg='#bdc3c7'
        ).pack(side=tk.LEFT, padx=10, pady=5)
        
        # Initialize with a default calculation
        self.calculate_and_visualize()
    
    def format_frequency(self, freq):
        """Format frequency with appropriate unit."""
        if freq >= 1e9:
            return f"{freq/1e9:.2f} GHz"
        elif freq >= 1e6:
            return f"{freq/1e6:.2f} MHz"
        elif freq >= 1e3:
            return f"{freq/1e3:.2f} kHz"
        else:
            return f"{freq:.2f} Hz"
    
    def convert_to_hz(self, freq, unit):
        """Convert frequency to Hz."""
        if unit == "kHz":
            return freq * 1e3
        elif unit == "MHz":
            return freq * 1e6
        elif unit == "GHz":
            return freq * 1e9
        else:  # Hz
            return freq
    
    def calculate_and_visualize(self):
        """Calculate wavelength and update visualization."""
        try:
            # Get frequency from input
            freq_input = float(self.freq_var.get())
            unit = self.unit_var.get()
            
            # Convert to Hz
            freq_hz = self.convert_to_hz(freq_input, unit)
            
            if freq_hz <= 0:
                raise ValueError("Frequency must be positive")
            
            # Calculate wavelength
            wavelength = self.c / freq_hz
         
            
            # Determine wave type
            wave_type = "Unknown"
            wave_desc = ""
            propagation = ""
            
            for band, (low, high, desc, prop) in self.bands.items():
                if low <= freq_hz < high:
                    wave_type = band
                    wave_desc = desc
                    propagation = prop
                    break
            
            if wave_type == "Unknown":
                if freq_hz < 3e3:
                    wave_type = "Sub-VLF"
                    wave_desc = "Below VLF range"
                    propagation = "Extremely limited propagation"
                elif freq_hz >= 300e9:
                    wave_type = "Beyond Microwave"
                    wave_desc = "Infrared and beyond"
                    propagation = "Optical propagation, line-of-sight"
            
            # Update results text
            self.results_text.delete(1.0, tk.END)
            results = f"""
                {'='*50}
                EM WAVE CALCULATION RESULTS
                {'='*50}

                Input Frequency: {freq_input} {unit}
                Frequency in Hz: {freq_hz:.2e} Hz

                Wavelength: {wavelength:.4e} meters
                In centimeters: {wavelength*100:.2f} cm
                In millimeters: {wavelength*1000:.2f} mm

                Wave Type: {wave_type}
                Description: {wave_desc}
                Propagation Mode: {propagation}

                {'='*50}
                ADDITIONAL INFORMATION
                {'='*50}
                Speed of Light (c): {self.c:.0f} m/s
                Frequency Range: {self.format_frequency(freq_hz)}

                Common Applications:
                {self.get_applications(wave_type)}
                """
            self.results_text.insert(1.0, results)
            
            # Update visualization
            self.update_visualization(freq_hz, wavelength, wave_type)
            
        except ValueError as e:
            messagebox.showerror("Input Error", f"Please enter a valid positive number for frequency.\nError: {e}")
    
    def get_applications(self, wave_type):
        """Get applications for the wave type."""
        applications = {
            "VLF": "• Submarine communication\n• Time signals\n• Geophysical surveys",
            "LF": "• AM broadcasting (longwave)\n• Navigation systems\n• Time signals",
            "MF": "• AM radio broadcasting\n• Maritime communication\n• Avalanche beacons",
            "HF": "• Shortwave broadcasting\n• Amateur radio\n• Aviation communication\n• Over-the-horizon radar",
            "VHF": "• FM radio broadcasting\n• Television broadcasting\n• Air traffic control\n• Maritime mobile",
            "UHF": "• Television broadcasting\n• Mobile phones\n• Wi-Fi\n• GPS\n• Satellite communication",
            "Microwave": "• Microwave ovens\n• Satellite communication\n• Radar systems\n• Wireless networks (5G)\n• Radio astronomy"
        }
        
        return applications.get(wave_type, "• Various specialized applications")
    
    def update_visualization(self, freq_hz, wavelength, wave_type):
        """Update the matplotlib plots."""
        # Clear previous plots
        self.ax1.clear()
        self.ax2.clear()
        
        # Plot 1: Wavelength vs Frequency (log scale)
        freqs = np.logspace(3, 12, 50)  # 1 kHz to 1 THz
        wavelengths = self.c / freqs
        
        self.ax1.loglog(freqs, wavelengths, 'b-', linewidth=2)
        self.ax1.loglog(freq_hz, wavelength, 'ro', markersize=10, label=f'Input: {self.format_frequency(freq_hz)}')
        
        # Add band regions
        colors = ['#FF9999', '#FFCC99', '#FFFF99', '#CCFF99', '#99FF99', '#99FFFF', '#9999FF']
        for i, (band, (low, high, _, _)) in enumerate(self.bands.items()):
            if i < len(colors):
                self.ax1.axvspan(low, high, alpha=0.2, color=colors[i], label=band)
        
        self.ax1.set_xlabel('Frequency (Hz)', fontweight='bold')
        self.ax1.set_ylabel('Wavelength (m)', fontweight='bold')
        self.ax1.set_title('Wavelength vs Frequency (Log-Log Scale)', fontweight='bold', fontsize=12)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.legend(loc='upper right', fontsize=8)
        
        # Plot 2: Wave type comparison
        bands_list = list(self.bands.keys())
        band_centers = [(self.bands[band][0] + self.bands[band][1]) / 2 for band in bands_list]
        band_widths = [self.bands[band][1] - self.bands[band][0] for band in bands_list]
        
        # Create bar chart
        y_pos = np.arange(len(bands_list))
        colors = plt.cm.Set3(np.linspace(0, 1, len(bands_list)))
        
        bars = self.ax2.barh(y_pos, band_widths, left=[self.bands[band][0] for band in bands_list], color=colors, edgecolor='black')
        
        # Highlight current band
        current_band_idx = bands_list.index(wave_type) if wave_type in bands_list else -1
        if current_band_idx >= 0:
            bars[current_band_idx].set_edgecolor('red')
            bars[current_band_idx].set_linewidth(3)
        
        # Add frequency marker
        self.ax2.axvline(x=freq_hz, color='red', linestyle='--', linewidth=2, label=f'Input: {self.format_frequency(freq_hz)}')
        
        self.ax2.set_xscale('log')
        self.ax2.set_xlabel('Frequency (Hz)', fontweight='bold')
        self.ax2.set_yticks(y_pos)
        self.ax2.set_yticklabels(bands_list)
        self.ax2.set_title('Electromagnetic Spectrum Bands', fontweight='bold', fontsize=12)
        self.ax2.legend(loc='lower right')
        self.ax2.grid(True, alpha=0.3, axis='x')
        
        # Adjust layout and redraw
        self.fig.tight_layout()
        self.canvas.draw()
    
    def run(self):
        """Start the application."""
        self.root.mainloop()

# Main function
if __name__ == "__main__":
    root = tk.Tk()
    app = EMWaveCalculator(root)
    app.run()