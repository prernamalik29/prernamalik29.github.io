#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fix the malformed HTML in index.html"""

# Read the file
with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and remove the malformed section (lines 676-701 approximately)
# We'll look for the broken Projects section and remove it

certificates_section = '''
        <!-- Certificates Section -->
        <section class="secondSection" id="certificates">
            <span class="text-gray">My Achievements</span>
            <h1>Certifications</h1>
            <p style="text-align: center; color: var(--text-secondary); font-size: 1.1rem; margin-bottom: 2rem; max-width: 800px; margin-left: auto; margin-right: auto;">Professional certifications demonstrating expertise and commitment to continuous learning.</p>

            <div class="box">
                <div class="verticle">
                    <div class="icon-wrapper">📊</div>
                    <div class="vertical-title">Enterprise Data Science</div>
                    <div class="vertical-desc">Getting Started with Enterprise Data Science - IBM Badge certification covering foundational concepts in enterprise-level data science applications and methodologies.</div>
                    <div style="margin-top: 1rem;"><a href="Getting_Started_with_Enterprise_Data_Science_Badge20240423_31_zwx557.pdf" target="_blank" style="color: var(--primary-color); text-decoration: none; font-weight: 600;">📎 View Certificate</a></div>
                </div>
                <div class="verticle">
                    <div class="icon-wrapper">☁️</div>
                    <div class="vertical-title">Journey to Cloud</div>
                    <div class="vertical-desc">Journey to Cloud: Envisioning Your Solution - IBM Badge certification demonstrating cloud solution design and implementation skills.</div>
                    <div style="margin-top: 1rem;"><a href="Journey_to_Cloud_Envisioning_Your_Solution_Badge20240424_31_mf1jpm.pdf" target="_blank" style="color: var(--primary-color); text-decoration: none; font-weight: 600;">📎 View Certificate</a></div>
                </div>
                <div class="verticle">
                    <div class="icon-wrapper">🐍</div>
                    <div class="vertical-title">Python Programming</div>
                    <div class="vertical-desc">Python Programming certification demonstrating proficiency in Python language fundamentals, data structures, and programming concepts.</div>
                    <div style="margin-top: 1rem;"><a href="Python-Certificate.pdf" target="_blank" style="color: var(--primary-color); text-decoration: none; font-weight: 600;">📎 View Certificate</a></div>
                </div>
                <div class="verticle">
                    <div class="icon-wrapper">☕</div>
                    <div class="vertical-title">Java Programming</div>
                    <div class="vertical-desc">Coursera Java Programming certification covering object-oriented programming, data structures, algorithms, and core Java development skills.</div>
                    <div style="margin-top: 1rem;"><a href="Coursera Java.pdf" target="_blank" style="color: var(--primary-color); text-decoration: none; font-weight: 600;">📎 View Certificate</a></div>
                </div>
            </div>
        </section>

'''

# Build the new file
new_lines = []
skip_until_line = -1
inserted_certificates = False

for i, line in enumerate(lines, 1):
    # Skip lines in the malformed section
    if skip_until_line > 0 and i <= skip_until_line:
        continue
    
    # Detect the start of the malformed section (around line 676)
    if i == 676 and 'Projects Slider Section' in line:
        # Skip the malformed section (lines 676-701)
        skip_until_line = 701
        # Insert certificates section instead
        if not inserted_certificates:
            new_lines.append(certificates_section)
            inserted_certificates = True
        continue
    
    new_lines.append(line)

# Write the fixed file
with open('index.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("Fixed index.html successfully!")
print(f"Removed malformed section (lines 676-701)")
print(f"Added certificates section")
