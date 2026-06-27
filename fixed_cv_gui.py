"""
Fixed CV Search GUI - Simple and reliable version
"""

import gradio as gr
import os
from pathlib import Path

class FixedCVSearchGUI:
    """Fixed GUI for CV search without upload issues."""
    
    def __init__(self):
        self.cv_content = ""
        self.cv_file_name = ""
        # Load existing CV if available
        self.load_existing_cv()
    
    def load_existing_cv(self):
        """Load existing CV from data/raw directory."""
        cv_files = ["Thanush_Chowdary_CV.txt", "Thanush_Chowdary_CV_processed.txt"]
        
        for cv_file in cv_files:
            cv_path = Path("data/raw") / cv_file
            if cv_path.exists():
                try:
                    with open(cv_path, 'r', encoding='utf-8') as f:
                        self.cv_content = f.read()
                        self.cv_file_name = cv_file
                    print(f"✅ Loaded existing CV: {cv_file}")
                    return True
                except Exception as e:
                    print(f"❌ Error loading {cv_file}: {e}")
        
        print("⚠️ No existing CV found")
        return False
    
    def process_text_input(self, text_content):
        """Process CV text directly input by user."""
        if not text_content.strip():
            return "❌ Please enter CV content", ""
        
        try:
            self.cv_content = text_content.strip()
            self.cv_file_name = "Direct_Input_CV.txt"
            
            # Save to data/raw/
            cv_dir = Path("data/raw")
            cv_dir.mkdir(parents=True, exist_ok=True)
            
            cv_path = cv_dir / self.cv_file_name
            with open(cv_path, 'w', encoding='utf-8') as f:
                f.write(self.cv_content)
            
            status_msg = f"""📝 **CV Content Processed Successfully**
**Length:** {len(self.cv_content)} characters
**Lines:** {len(self.cv_content.split(chr(10)))} lines
**Saved as:** {self.cv_file_name}
**Status:** ✅ Ready for search"""
            
            return status_msg, "✅ CV content processed successfully!"
            
        except Exception as e:
            return f"❌ Processing failed: {str(e)}", ""
    
    def search_cv_content(self, query):
        """Search CV content using simple text matching."""
        if not query.strip():
            return "Please enter a search query."
        
        if not self.cv_content:
            return "❌ No CV content available. Please input CV text first."
        
        try:
            query_lower = query.lower()
            lines = self.cv_content.split('\n')
            
            # Find relevant lines
            relevant_lines = []
            query_words = query_lower.split()
            
            for line in lines:
                line_lower = line.lower()
                if any(word in line_lower for word in query_words):
                    relevant_lines.append(line.strip())
            
            if not relevant_lines:
                return f"❌ No matches found for: '{query}'\n\nTry different keywords or check CV content."
            
            # Organize results
            response = f"🎯 **Search Results for:** {query}\n\n"
            response += f"📊 **Found {len(relevant_lines)} matches**\n\n"
            
            # Group by sections
            current_section = ""
            section_content = []
            
            for line in relevant_lines[:15]:  # Show top 15 matches
                if line.isupper() and len(line) < 50:  # Likely a section header
                    if section_content:
                        response += f"### {current_section}\n"
                        for content in section_content[:3]:  # Max 3 per section
                            response += f"• {content}\n"
                        response += "\n"
                        section_content = []
                    current_section = line.replace(':', '').strip()
                else:
                    if line:
                        section_content.append(line)
            
            # Add remaining content
            if section_content:
                response += f"### {current_section if current_section else 'Additional Information'}\n"
                for content in section_content[:5]:
                    response += f"• {content}\n"
            
            return response
            
        except Exception as e:
            return f"❌ Search failed: {str(e)}"
    
    def get_cv_status(self):
        """Get current CV status."""
        if not self.cv_content:
            return """
## 📊 CV Status: Not Loaded

❌ No CV content available

**Next Steps:**
1. Use the "Input CV Text" tab to paste your CV content
2. Or check if CV files exist in data/raw/ directory

**Supported Actions:** 
- Direct text input ✅
- Search functionality ✅
"""
        
        # Extract key info
        lines = [line.strip() for line in self.cv_content.split('\n') if line.strip()]
        
        status = f"""
## 📊 CV Status: ✅ Loaded

**📄 File:** {self.cv_file_name}
**📝 Content:** {len(self.cv_content)} characters
**📑 Lines:** {len(lines)} lines

**🔍 Search Ready:** ✅ Yes

**💡 Quick Search Suggestions:**
- Technical skills: "programming languages", "technologies"
- Education: "education", "degree", "university"
- Experience: "work experience", "employment", "job"
- Projects: "projects", "applications", "systems"

**📊 Sample Content Preview:**
"""
        
        # Add preview of first few lines
        for i, line in enumerate(lines[:5]):
            if line:
                status += f"{i+1}. {line[:60]}{'...' if len(line) > 60 else ''}\n"
        
        return status

def create_interface():
    """Create the fixed Gradio interface."""
    
    gui = FixedCVSearchGUI()
    
    with gr.Blocks(title="CV Search System - Fixed", theme=gr.themes.Default()) as app:
        
        gr.Markdown("# 🎯 CV Search System")
        gr.Markdown("**Simple and reliable CV content search**")
        
        with gr.Tabs():
            
            # Tab 1: CV Input
            with gr.TabItem("📝 Input CV Text"):
                gr.Markdown("### Enter or Paste Your CV Content")
                
                cv_input = gr.Textbox(
                    label="CV Content",
                    placeholder="Paste your complete CV content here...",
                    lines=15,
                    max_lines=20
                )
                
                process_btn = gr.Button("📋 Process CV Content", variant="primary")
                
                with gr.Row():
                    process_status = gr.Textbox(
                        label="Processing Status",
                        lines=6,
                        interactive=False
                    )
                    process_result = gr.Textbox(
                        label="Result",
                        lines=2,
                        interactive=False
                    )
                
                process_btn.click(
                    fn=gui.process_text_input,
                    inputs=[cv_input],
                    outputs=[process_status, process_result]
                )
            
            # Tab 2: Search
            with gr.TabItem("🔍 Search CV"):
                gr.Markdown("### Search Your CV Content")
                
                with gr.Row():
                    with gr.Column(scale=4):
                        search_input = gr.Textbox(
                            label="Search Query",
                            placeholder="Enter keywords to search for...",
                            lines=2
                        )
                    with gr.Column(scale=1):
                        search_btn = gr.Button("🔍 Search", variant="primary")
                
                search_output = gr.Textbox(
                    label="Search Results",
                    lines=20,
                    interactive=False
                )
                
                # Quick search buttons
                gr.Markdown("### 🚀 Quick Searches")
                
                with gr.Row():
                    tech_btn = gr.Button("💻 Tech Skills")
                    edu_btn = gr.Button("🎓 Education") 
                    exp_btn = gr.Button("💼 Experience")
                    proj_btn = gr.Button("🚀 Projects")
                
                # Search actions
                search_btn.click(
                    fn=gui.search_cv_content,
                    inputs=[search_input],
                    outputs=[search_output]
                )
                
                search_input.submit(
                    fn=gui.search_cv_content,
                    inputs=[search_input],
                    outputs=[search_output]
                )
                
                # Quick search actions
                tech_btn.click(
                    fn=lambda: gui.search_cv_content("programming languages technologies skills technical"),
                    outputs=[search_output]
                )
                
                edu_btn.click(
                    fn=lambda: gui.search_cv_content("education degree university college qualification"),
                    outputs=[search_output]
                )
                
                exp_btn.click(
                    fn=lambda: gui.search_cv_content("work experience employment job career position"),
                    outputs=[search_output]
                )
                
                proj_btn.click(
                    fn=lambda: gui.search_cv_content("projects applications systems developed built"),
                    outputs=[search_output]
                )
            
            # Tab 3: Status
            with gr.TabItem("📊 CV Status"):
                gr.Markdown("### Check CV Status and Information")
                
                status_btn = gr.Button("🔄 Check Status", variant="secondary")
                status_output = gr.Markdown(
                    value=gui.get_cv_status()
                )
                
                status_btn.click(
                    fn=gui.get_cv_status,
                    outputs=[status_output]
                )
            
            # Tab 4: Instructions
            with gr.TabItem("📖 Instructions"):
                gr.Markdown("""
### 🚀 How to Use This System

#### Step 1: Input Your CV
1. Go to **"Input CV Text"** tab
2. Copy and paste your complete CV content
3. Click **"Process CV Content"**
4. Wait for confirmation message

#### Step 2: Search Your CV  
1. Go to **"Search CV"** tab
2. Enter search keywords in the text box
3. Click **"Search"** or press Enter
4. Use quick search buttons for common queries

#### Step 3: Check Status
1. Go to **"CV Status"** tab
2. Click **"Check Status"** to see CV information
3. Review content preview and search suggestions

### 💡 Search Tips

**Effective Keywords:**
- For skills: "programming", "languages", "technologies"
- For education: "degree", "university", "education"  
- For experience: "work", "experience", "employment", "job"
- For projects: "projects", "applications", "developed"

**Search Features:**
- ✅ Case-insensitive matching
- ✅ Multiple keyword support
- ✅ Organized results by sections
- ✅ Quick search buttons

### 🔧 System Information
- **No file upload required** - Direct text input
- **Simple keyword matching** - Fast and reliable
- **Section organization** - Structured results
- **Local processing** - No external dependencies
                """)
        
        # Footer
        gr.Markdown("---")
        gr.Markdown("🔧 **Fixed CV Search System** | Reliable text-based CV search")
    
    return app

def main():
    """Launch the fixed CV search application."""
    print("🚀 Starting Fixed CV Search System...")
    print("=" * 50)
    
    try:
        # Create interface
        app = create_interface()
        
        print("🌐 Launching interface...")
        print("📱 Access at: http://localhost:7864")
        print("🔧 This version uses direct text input (no file upload)")
        print("=" * 50)
        
        # Launch with specific settings to avoid issues
        app.launch(
            server_name="127.0.0.1",
            server_port=7864,
            share=False,
            debug=False,
            show_error=True,
            quiet=False
        )
        
    except Exception as e:
        print(f"❌ Failed to launch: {e}")
        print("🔧 Trying alternative configuration...")
        
        # Try with minimal config
        app = create_interface()
        app.launch(
            server_port=7865,
            debug=False
        )

if __name__ == "__main__":
    main()