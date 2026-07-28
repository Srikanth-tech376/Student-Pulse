import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
from io import BytesIO
import base64

# Optimize matplotlib for performance
plt.rcParams['figure.max_open_warning'] = 0
plt.rcParams['figure.dpi'] = 80  # Lower DPI for faster rendering
plt.rcParams['savefig.dpi'] = 80
plt.rcParams['font.size'] = 8
plt.rcParams['lines.linewidth'] = 1
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['xtick.labelsize'] = 8
plt.rcParams['ytick.labelsize'] = 8

# Color palette
COLOR_GREEN = '#2ecc71'
COLOR_BLUE = '#3498db'
COLOR_ORANGE = '#f39c12'
COLOR_RED = '#e74c3c'
COLOR_GRAY = '#95a5a6'
COLOR_DARK = '#34495e'

def get_color(value):
    """Get color based on marks"""
    if value >= 85:
        return COLOR_GREEN
    elif value >= 70:
        return COLOR_BLUE
    elif value >= 50:
        return COLOR_ORANGE
    else:
        return COLOR_RED

def get_student_performance_chart(student):
    """Generate a bar chart for student subject performance"""
    try:
        subjects = ['1st_Language', '2nd_Language', '3rd_Language', 'Mathematics', 'Science', 'Social']
        marks = []
        subject_labels = ['1st Lang', '2nd Lang', '3rd Lang', 'Math', 'Science', 'Social']
        
        for sub in subjects:
            try:
                marks.append(float(student.get(sub, 0) or 0))
            except:
                marks.append(0)
        
        fig, ax = plt.subplots(figsize=(7.5, 4))
        colors = [get_color(m) for m in marks]
        bars = ax.bar(subject_labels, marks, color=colors, edgecolor=COLOR_DARK, linewidth=1, width=0.65)
        
        avg = np.mean(marks)
        ax.axhline(y=avg, color=COLOR_GRAY, linestyle='--', linewidth=1.5, label=f'Avg: {avg:.1f}')
        
        ax.set_ylabel('Marks', fontsize=9, fontweight='bold')
        ax.set_title('Subject Performance', fontsize=11, fontweight='bold', pad=8)
        ax.set_ylim(0, 105)
        ax.grid(axis='y', alpha=0.2, linestyle=':')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                       f'{int(height)}', ha='center', va='bottom', fontweight='bold', fontsize=8)
        
        ax.legend(loc='upper right', fontsize=8)
        fig.subplots_adjust(left=0.1, right=0.95, top=0.93, bottom=0.12)
        return fig_to_base64(fig)
    except Exception as e:
        print(f"Error generating performance chart: {e}")
        return None

def get_student_radar_chart(student):
    """Generate a radar chart for student performance (optimized)"""
    try:
        subjects = ['1st_Language', '2nd_Language', '3rd_Language', 'Mathematics', 'Science', 'Social']
        subject_labels = ['1st Lang', '2nd Lang', '3rd Lang', 'Math', 'Science', 'Social']
        marks = [float(student.get(sub, 0) or 0) for sub in subjects]
        
        angles = np.linspace(0, 2 * np.pi, len(subject_labels), endpoint=False).tolist()
        marks_plot = marks + [marks[0]]
        angles_plot = angles + [angles[0]]
        
        fig, ax = plt.subplots(figsize=(6.5, 6), subplot_kw=dict(projection='polar'))
        ax.plot(angles_plot, marks_plot, 'o-', linewidth=1.5, color=COLOR_BLUE)
        ax.fill(angles_plot, marks_plot, alpha=0.2, color=COLOR_BLUE)
        
        ax.set_xticks(angles)
        ax.set_xticklabels(subject_labels, fontsize=8)
        ax.set_ylim(0, 100)
        ax.set_yticks([20, 40, 60, 80, 100])
        ax.set_yticklabels(fontsize=7)
        ax.set_title('Performance Overview', fontsize=11, fontweight='bold', pad=10)
        ax.grid(True, linewidth=0.5)
        
        fig.subplots_adjust(left=0.1, right=0.95, top=0.92, bottom=0.05)
        return fig_to_base64(fig)
    except Exception as e:
        print(f"Error generating radar chart: {e}")
        return None

def get_all_students_comparison(students):
    """Generate comparison chart for all students (optimized)"""
    try:
        subjects = ['1st_Language', '2nd_Language', '3rd_Language', 'Mathematics', 'Science', 'Social']
        averages = []
        names = []
        
        for s in students:
            marks = [float(s.get(sub, 0) or 0) for sub in subjects if s.get(sub)]
            if marks:
                averages.append(np.mean(marks))
                names.append(s.get('Name', 'Unknown')[:15])
        
        num = len(students)
        fig_width = min(max(9, num * 0.7), 16)
        fig, ax = plt.subplots(figsize=(fig_width, 5))
        
        colors = [get_color(a) for a in averages]
        bars = ax.bar(names, averages, color=colors, edgecolor=COLOR_DARK, linewidth=1, width=0.65)
        
        overall_avg = np.mean(averages)
        ax.axhline(y=overall_avg, color=COLOR_GRAY, linestyle='--', linewidth=1.5, label=f'Avg: {overall_avg:.1f}')
        
        ax.set_ylabel('Average Marks', fontsize=9, fontweight='bold')
        ax.set_title('Student Comparison', fontsize=11, fontweight='bold', pad=8)
        ax.set_ylim(0, 105)
        ax.grid(axis='y', alpha=0.2, linestyle=':')
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)
        
        for bar, avg in zip(bars, averages):
            if avg > 0:
                ax.text(bar.get_x() + bar.get_width()/2., avg + 1.2,
                       f'{avg:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=8)
        
        ax.legend(loc='upper right', fontsize=8)
        fig.subplots_adjust(left=0.08, right=0.95, top=0.92, bottom=0.15)
        return fig_to_base64(fig)
    except Exception as e:
        print(f"Error generating comparison chart: {e}")
        return None

def get_class_statistics(students):
    """Generate class statistics visualization (optimized)"""
    try:
        subjects = ['1st_Language', '2nd_Language', '3rd_Language', 'Mathematics', 'Science', 'Social']
        subject_labels = ['1st Lang', '2nd Lang', '3rd Lang', 'Math', 'Science', 'Social']
        
        # Calculate stats efficiently
        subject_stats = {}
        for sub in subjects:
            marks = [float(s.get(sub, 0) or 0) for s in students if s.get(sub)]
            if marks:
                subject_stats[sub] = {
                    'mean': np.mean(marks),
                    'std': np.std(marks)
                }
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 9))
        fig.suptitle('Class Statistics', fontsize=13, fontweight='bold', y=0.995)
        
        # Mean comparison
        means = [subject_stats[sub]['mean'] for sub in subjects if sub in subject_stats]
        bars1 = axes[0, 0].bar(subject_labels, means, color=COLOR_BLUE, edgecolor=COLOR_DARK, linewidth=1, width=0.65)
        axes[0, 0].set_title('Average by Subject', fontweight='bold', fontsize=10)
        axes[0, 0].set_ylabel('Marks', fontweight='bold', fontsize=9)
        axes[0, 0].set_ylim(0, 100)
        axes[0, 0].grid(axis='y', alpha=0.2, linestyle=':')
        plt.setp(axes[0, 0].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)
        
        for bar in bars1:
            h = bar.get_height()
            if h > 0:
                axes[0, 0].text(bar.get_x() + bar.get_width()/2., h + 1,
                               f'{h:.0f}', ha='center', va='bottom', fontsize=7, fontweight='bold')
        
        # Box plot
        data_for_box = []
        for sub in subjects:
            marks = [float(s.get(sub, 0) or 0) for s in students if s.get(sub)]
            if marks:
                data_for_box.append(marks)
        
        bp = axes[0, 1].boxplot(data_for_box, labels=[l for i, l in enumerate(subject_labels) if subjects[i] in subject_stats],
                                patch_artist=True)
        for patch in bp['boxes']:
            patch.set_facecolor(COLOR_RED)
            patch.set_alpha(0.6)
        axes[0, 1].set_title('Distribution by Subject', fontweight='bold', fontsize=10)
        axes[0, 1].set_ylabel('Marks', fontweight='bold', fontsize=9)
        axes[0, 1].grid(axis='y', alpha=0.2, linestyle=':')
        plt.setp(axes[0, 1].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)
        
        # Standard deviation
        stds = [subject_stats[sub]['std'] for sub in subjects if sub in subject_stats]
        bars2 = axes[1, 0].bar(subject_labels, stds, color=COLOR_ORANGE, edgecolor=COLOR_DARK, linewidth=1, width=0.65)
        axes[1, 0].set_title('Variability (Std Dev)', fontweight='bold', fontsize=10)
        axes[1, 0].set_ylabel('Std Dev', fontweight='bold', fontsize=9)
        axes[1, 0].grid(axis='y', alpha=0.2, linestyle=':')
        plt.setp(axes[1, 0].xaxis.get_majorticklabels(), rotation=45, ha='right', fontsize=8)
        
        # Grade distribution
        grade_counts = {'Excellent': 0, 'Good': 0, 'Pass': 0, 'Needs Imp': 0}
        for s in students:
            avg = calculate_average(s)
            if avg >= 85:
                grade_counts['Excellent'] += 1
            elif avg >= 70:
                grade_counts['Good'] += 1
            elif avg >= 50:
                grade_counts['Pass'] += 1
            else:
                grade_counts['Needs Imp'] += 1
        
        colors_pie = [COLOR_GREEN, COLOR_BLUE, COLOR_ORANGE, COLOR_RED]
        wedges, texts, autotexts = axes[1, 1].pie(grade_counts.values(), labels=grade_counts.keys(),
                                                     autopct='%1.0f%%', colors=colors_pie, startangle=90,
                                                     textprops={'fontsize': 8, 'fontweight': 'bold'})
        for autotext in autotexts:
            autotext.set_color('white')
        axes[1, 1].set_title('Grade Distribution', fontweight='bold', fontsize=10)
        
        fig.subplots_adjust(left=0.08, right=0.97, top=0.92, bottom=0.1, wspace=0.3, hspace=0.35)
        return fig_to_base64(fig)
    except Exception as e:
        print(f"Error generating statistics chart: {e}")
        return None

def fig_to_base64(fig):
    """Convert matplotlib figure to base64 string (optimized)"""
    buffer = BytesIO()
    fig.savefig(buffer, format='png', dpi=80, bbox_inches='tight', pad_inches=0.2, facecolor='white')
    buffer.seek(0)
    image_base64 = base64.b64encode(buffer.read()).decode()
    plt.close(fig)
    buffer.close()
    return f'data:image/png;base64,{image_base64}'

def calculate_average(student):
    """Calculate average score for a student"""
    subjects = ['1st_Language','2nd_Language','3rd_Language','Mathematics','Science','Social']
    values = []
    for sub in subjects:
        v = student.get(sub, '')
        try:
            values.append(float(v))
        except Exception:
            pass
    return round(sum(values)/len(values), 1) if values else 0