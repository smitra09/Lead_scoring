import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import re
from typing import Dict, List, Any

# Set page config
st.set_page_config(page_title="Lead Scoring Dashboard", layout="wide")


# ==================== AI AGENT CLASS ====================
class LeadScoringAgent:
    """AI Agent for analyzing lead scoring data with natural language interface"""
    
    def __init__(self, scores_df: pd.DataFrame, summary_df: pd.DataFrame):
        self.scores_df = scores_df
        self.summary_df = summary_df
        
    def get_summary_stats(self) -> Dict[str, Any]:
        return {
            'total_leads': len(self.scores_df),
            'avg_score': float(self.scores_df['Lead_Score'].mean()),
            'median_score': float(self.scores_df['Lead_Score'].median()),
            'min_score': float(self.scores_df['Lead_Score'].min()),
            'max_score': float(self.scores_df['Lead_Score'].max()),
            'std_score': float(self.scores_df['Lead_Score'].std()),
            'conversion_rate': float(self.scores_df['Actual_Conversion'].mean() * 100)
        }
    
    def get_tier_breakdown(self):
        return self.scores_df['Tier'].value_counts().sort_values(ascending=False)
    
    def get_segment_breakdown(self):
        return self.scores_df['Segment'].value_counts().sort_values(ascending=False)
    
    def get_conversion_by_tier(self):
        conversion_stats = self.scores_df.groupby('Tier').agg({
            'Actual_Conversion': ['sum', 'count', 'mean']
        }).round(4)
        conversion_stats.columns = ['Conversions', 'Total', 'Conversion_Rate']
        conversion_stats['Conversion_Rate'] = (conversion_stats['Conversion_Rate'] * 100).round(2)
        return conversion_stats
    
    def get_top_leads(self, n: int = 10):
        return self.scores_df.nlargest(n, 'Lead_Score')
    
    def find_high_potential_leads(self, score_threshold: float = 70):
        return self.scores_df[self.scores_df['Lead_Score'] >= score_threshold].sort_values('Lead_Score', ascending=False)
    
    def get_insights(self) -> List[str]:
        insights = []
        conv_by_tier = self.get_conversion_by_tier()
        best_tier = conv_by_tier['Conversion_Rate'].idxmax()
        best_rate = conv_by_tier.loc[best_tier, 'Conversion_Rate']
        insights.append(f"🎯 {best_tier} tier has the highest conversion rate ({best_rate}%)")
        
        seg_counts = self.get_segment_breakdown()
        top_segment = seg_counts.idxmax()
        top_count = seg_counts[top_segment]
        percent = (top_count / len(self.scores_df) * 100)
        insights.append(f"📊 {top_segment} segment has the most leads ({top_count}, {percent:.1f}%)")
        
        return insights
    
    def query(self, question: str) -> str:
        question_lower = question.lower()
        
        if any(word in question_lower for word in ['summary', 'overview', 'stats', 'statistics']):
            stats = self.get_summary_stats()
            return f"📊 **Lead Scoring Summary**\n- Total Leads: {stats['total_leads']:,}\n- Avg Score: {stats['avg_score']:.2f}\n- Conversion Rate: {stats['conversion_rate']:.2f}%"
        
        elif any(word in question_lower for word in ['tier', 'tiers']):
            breakdown = self.get_tier_breakdown()
            return f"🏆 **Tier Breakdown**\n" + breakdown.to_string()
        
        elif any(word in question_lower for word in ['segment', 'segments']):
            breakdown = self.get_segment_breakdown()
            return f"🎯 **Segment Breakdown**\n" + breakdown.to_string()
        
        elif any(word in question_lower for word in ['conversion', 'convert']):
            conv_by_tier = self.get_conversion_by_tier()
            return f"💰 **Conversion Rate by Tier**\n" + conv_by_tier.to_string()
        
        elif any(word in question_lower for word in ['top', 'best', 'highest']):
            n = self._extract_number(question_lower, default=10)
            top_leads = self.get_top_leads(n)
            return f"⭐ **Top {n} Leads**\n" + top_leads[['Lead_ID', 'Lead_Score', 'Tier', 'Segment', 'Actual_Conversion']].head(n).to_string()
        
        elif any(word in question_lower for word in ['insight', 'recommend', 'advice']):
            insights = self.get_insights()
            return "💡 **Key Insights**\n" + "\n".join([f"{i+1}. {insight}" for i, insight in enumerate(insights)])
        
        else:
            return """I can help you analyze lead scoring data! Try asking:
            - "Show me summary statistics"
            - "What are the tiers?"
            - "List conversion rates"
            - "Show top 10 leads"
            - "Give me insights"
            """
    
    @staticmethod
    def _extract_number(text: str, default: int = 10) -> int:
        numbers = re.findall(r'\d+', text)
        return int(numbers[0]) if numbers else default

# Load data
@st.cache_data
def load_data():
    # Get the directory where this script is located
    current_dir = os.path.dirname(os.path.abspath(__file__))
    summary_path = os.path.join(current_dir, "lead_scoring_summary.csv")
    scores_path = os.path.join(current_dir, "lead_scores_0_100.csv")
    
    try:
        summary_df = pd.read_csv(summary_path)
        scores_df = pd.read_csv(scores_path)
        return summary_df, scores_df
    except FileNotFoundError as e:
        st.error(f"Error: Could not find CSV files. {e}")
        st.stop()

# Initialize agent
@st.cache_resource
def get_agent(scores_df, summary_df):
    return LeadScoringAgent(scores_df, summary_df)

summary_df, scores_df = load_data()
agent = get_agent(scores_df, summary_df)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Title
st.title("📊 Lead Scoring Dashboard")
st.markdown("---")

# Sidebar for navigation
page = st.sidebar.radio("Navigation", ["Overview", "Lead Analysis", "Segments & Tiers", "Detailed Search", "🤖 AI Agent"])

# ==================== PAGE 1: OVERVIEW ====================
if page == "Overview":
    st.header("Summary Metrics")
    
    # Create two columns for metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_leads = int(summary_df[summary_df['Metric'] == 'Total Leads']['Value'].values[0])
        st.metric("Total Leads", f"{total_leads:,}")
    
    with col2:
        avg_score = float(summary_df[summary_df['Metric'] == 'Average Score']['Value'].values[0])
        st.metric("Average Score", f"{avg_score:.2f}")
    
    with col3:
        median_score = float(summary_df[summary_df['Metric'] == 'Median Score']['Value'].values[0])
        st.metric("Median Score", f"{median_score:.2f}")
    
    with col4:
        max_score = float(summary_df[summary_df['Metric'] == 'Max Score']['Value'].values[0])
        st.metric("Max Score", f"{max_score:.2f}")
    
    st.markdown("---")
    
    # Summary Table
    st.subheader("Key Statistics")
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

# ==================== PAGE 2: LEAD ANALYSIS ====================
elif page == "Lead Analysis":
    st.header("Lead Score Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Score Distribution
        st.subheader("Score Distribution")
        fig, ax = plt.subplots()
        ax.hist(scores_df['Lead_Score'], bins=50, color='steelblue', edgecolor='black')
        ax.set_xlabel('Lead Score')
        ax.set_ylabel('Frequency')
        ax.set_title('Distribution of Lead Scores')
        st.pyplot(fig)
    
    with col2:
        # Conversion Rate by Tier
        st.subheader("Conversion Rate by Tier")
        conversion_by_tier = scores_df.groupby('Tier').agg({
            'Actual_Conversion': ['sum', 'count', 'mean']
        }).round(3)
        
        fig, ax = plt.subplots()
        tier_conversion = scores_df.groupby('Tier').agg({'Actual_Conversion': 'mean'}) * 100
        tier_conversion.plot(kind='bar', ax=ax, color='coral', legend=False)
        ax.set_ylabel('Conversion Rate (%)')
        ax.set_xlabel('Tier')
        ax.set_title('Conversion Rate by Tier')
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
        st.pyplot(fig)
    
    st.markdown("---")
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Lead Score vs Conversion Probability
        st.subheader("Score vs Conversion Probability")
        fig, ax = plt.subplots()
        scatter = ax.scatter(scores_df['Lead_Score'], scores_df['Conversion_Probability'], 
                            c=scores_df['Actual_Conversion'], cmap='RdYlGn', alpha=0.6)
        ax.set_xlabel('Lead Score')
        ax.set_ylabel('Conversion Probability')
        ax.set_title('Lead Score vs Conversion Probability')
        plt.colorbar(scatter, ax=ax, label='Actual Conversion')
        st.pyplot(fig)
    
    with col4:
        # Top Segments by Count
        st.subheader("Leads by Segment")
        segment_counts = scores_df['Segment'].value_counts()
        fig, ax = plt.subplots()
        segment_counts.plot(kind='pie', ax=ax, autopct='%1.1f%%', colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
        ax.set_ylabel('')
        ax.set_title('Distribution of Segments')
        st.pyplot(fig)

# ==================== PAGE 3: SEGMENTS & TIERS ====================
elif page == "Segments & Tiers":
    st.header("Segments & Tiers Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Breakdown by Tier")
        tier_data = []
        for tier in ['Platinum', 'Silver', 'Gold', 'Bronze', 'Standard', 'Nurture', 'Cold']:
            count_key = f"{tier} Leads" if tier in ['Platinum', 'Gold', 'Silver', 'Bronze'] else None
            if count_key and count_key in summary_df['Metric'].values:
                count = int(summary_df[summary_df['Metric'] == count_key]['Value'].values[0])
                tier_data.append({"Tier": tier, "Count": count})
        
        if tier_data:
            tier_df = pd.DataFrame(tier_data)
            fig, ax = plt.subplots()
            ax.barh(tier_df['Tier'], tier_df['Count'], color='steelblue')
            ax.set_xlabel('Number of Leads')
            ax.set_title('Leads by Tier')
            st.pyplot(fig)
    
    with col2:
        st.subheader("Breakdown by Segment")
        segment_data = []
        segments = ['Hot Segment', 'Warm Segment', 'Lukewarm Segment', 'Cold Segment']
        for segment in segments:
            if segment in summary_df['Metric'].values:
                count = int(summary_df[summary_df['Metric'] == segment]['Value'].values[0])
                segment_data.append({"Segment": segment.replace(' Segment', ''), "Count": count})
        
        if segment_data:
            segment_df = pd.DataFrame(segment_data)
            fig, ax = plt.subplots()
            colors = ['#ff6b6b', '#ffd93d', '#6bcf7f', '#4d96ff']
            ax.bar(segment_df['Segment'], segment_df['Count'], color=colors)
            ax.set_ylabel('Number of Leads')
            ax.set_title('Leads by Segment')
            ax.tick_params(axis='x', rotation=45)
            st.pyplot(fig)
    
    st.markdown("---")
    st.subheader("Tier & Segment Details")
    
    # Create detailed table
    tier_segment_table = scores_df.groupby(['Tier', 'Segment']).agg({
        'Lead_ID': 'count',
        'Lead_Score': 'mean',
        'Actual_Conversion': 'sum'
    }).round(2)
    tier_segment_table.columns = ['Count', 'Avg Score', 'Conversions']
    st.dataframe(tier_segment_table, use_container_width=True)

# ==================== PAGE 4: DETAILED SEARCH ====================
elif page == "Detailed Search":
    st.header("Lead Search & Filter")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_tier = st.multiselect("Select Tier", scores_df['Tier'].unique(), default=scores_df['Tier'].unique())
    
    with col2:
        selected_segment = st.multiselect("Select Segment", scores_df['Segment'].unique(), default=scores_df['Segment'].unique())
    
    with col3:
        score_range = st.slider("Lead Score Range", 
                                float(scores_df['Lead_Score'].min()), 
                                float(scores_df['Lead_Score'].max()), 
                                (float(scores_df['Lead_Score'].min()), float(scores_df['Lead_Score'].max())))
    
    # Apply filters
    filtered_df = scores_df[
        (scores_df['Tier'].isin(selected_tier)) &
        (scores_df['Segment'].isin(selected_segment)) &
        (scores_df['Lead_Score'] >= score_range[0]) &
        (scores_df['Lead_Score'] <= score_range[1])
    ]
    
    # Additional filters
    col4, col5 = st.columns(2)
    
    with col4:
        conversion_filter = st.radio("Conversion Status", ["All", "Converted", "Not Converted"])
        if conversion_filter == "Converted":
            filtered_df = filtered_df[filtered_df['Actual_Conversion'] == 1]
        elif conversion_filter == "Not Converted":
            filtered_df = filtered_df[filtered_df['Actual_Conversion'] == 0]
    
    with col5:
        sort_by = st.selectbox("Sort by", ["Lead_ID", "Lead_Score", "Conversion_Probability"])
    
    # Sort and display
    filtered_df = filtered_df.sort_values(sort_by, ascending=False)
    
    st.subheader(f"Results: {len(filtered_df)} Leads")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    
    # Download button
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="Download Filtered Data",
        data=csv,
        file_name="filtered_leads.csv",
        mime="text/csv"
    )

# ==================== PAGE 5: AI AGENT ====================
elif page == "🤖 AI Agent":
    st.header("🤖 AI Agent - Lead Scoring Analyst")
    
    st.markdown("""
    **Ask me anything about your lead scoring data!** I can help you with:
    - 📊 Summary statistics and overview
    - 🏆 Breakdown by tier or segment
    - 💰 Conversion rate analysis
    - ⭐ Top performing leads
    - 💡 Insights and recommendations
    """)
    
    st.markdown("---")
    
    # Initialize session state for conversation history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display conversation history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    user_input = st.chat_input("Ask about your lead scoring data...")
    
    if user_input:
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Get agent response
        response = agent.query(user_input)
        
        # Add assistant response to history
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)
    
    # Sidebar with quick actions
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎯 Quick Actions")
    
    if st.sidebar.button("📊 Summary Statistics"):
        st.session_state.messages.append({"role": "user", "content": "Show me summary statistics"})
        response = agent.query("Show me summary statistics")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
    
    if st.sidebar.button("⭐ Top 10 Leads"):
        st.session_state.messages.append({"role": "user", "content": "Show me the top 10 leads"})
        response = agent.query("Show me the top 10 leads")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
    
    if st.sidebar.button("💡 Get Insights"):
        st.session_state.messages.append({"role": "user", "content": "Give me insights"})
        response = agent.query("Give me insights")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
    
    if st.sidebar.button("🏆 Tier Analysis"):
        st.session_state.messages.append({"role": "user", "content": "What about the tiers?"})
        response = agent.query("What about the tiers?")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
    
    if st.sidebar.button("🎯 Segment Analysis"):
        st.session_state.messages.append({"role": "user", "content": "Break down by segments"})
        response = agent.query("Break down by segments")
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()
    
    if st.sidebar.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

st.markdown("---")
st.markdown("*Lead Scoring Dashboard - Built with Streamlit*")
