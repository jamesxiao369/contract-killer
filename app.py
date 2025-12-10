import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import datetime
import os

# ---------------------------------------------------------
# 1. 门面装修：营造极度专业的“律所感”
# ---------------------------------------------------------
st.set_page_config(
    page_title="合同卫士 · 霸王条款粉碎机",
    page_icon="⚖️",
    layout="centered"
)

# 自定义 CSS，让按钮变红，增加警示感
st.markdown("""
    <style>
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        width: 100%;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

st.title("⚖️ 商业合同·风险审计系统")
st.caption("专为中小企业/自由职业者设计 · 由阿里通义千问(Qwen-Plus)驱动")

# ---------------------------------------------------------
# 2. 侧边栏：配置区
# ---------------------------------------------------------
with st.sidebar:
    # ---------------------------------------------------------
    # 🔐 门禁系统 (这才是收钱的关键！)
    # ---------------------------------------------------------
    st.header("🔐 访问验证") 
    # 设置一个您的专属密码，比如 "8888" 或者今天的日期 
    access_pwd = st.text_input("请输入访问通行证 (联系管理员获取)", type="password") 
    
    # 这里是您验证密码的逻辑 
    if access_pwd != "vip888":  # <--- 修改这里，设置您的密码 
        st.warning("⚠️ 请输入正确的通行证密码才能启动系统") 
        st.stop()  # 密码不对，直接停止运行，后面的代码都不会跑 
    
    st.success("✅ 身份验证通过！") 
    
    # 既然验证通过了，这里就由您在后台提供 Key，不用客户填了 
    # 在部署时，我们把 Key 放在云端的“Secrets”里，非常安全 
    # 现在本地测试，您可以暂时写死，或者用 os.environ 
    # 假设您部署后会配置这个环境变量，或者您现在暂时填在这里测试 
    # 优先从环境变量获取，其次使用st.secrets，最后使用默认值
    api_key = os.getenv("ALIBABA_CLOUD_API_KEY") or os.getenv("ALIYUN_API_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("API_KEY") or st.secrets.get("ALI_API_KEY", "sk-xxxxxxxxxxxx")
    
    # 添加调试信息，显示环境变量状态
    with st.expander("🔍 环境变量调试信息"):
        st.text(f"ALIBABA_CLOUD_API_KEY: {'存在' if os.getenv('ALIBABA_CLOUD_API_KEY') else '不存在'}")
        st.text(f"ALIYUN_API_KEY: {'存在' if os.getenv('ALIYUN_API_KEY') else '不存在'}")
        st.text(f"DASHSCOPE_API_KEY: {'存在' if os.getenv('DASHSCOPE_API_KEY') else '不存在'}")
        st.text(f"API_KEY: {'存在' if os.getenv('API_KEY') else '不存在'}")
    
    st.markdown("---")
    
    # 审计配置
    st.header("⚙️ 审计配置")
    user_role = st.radio("您的身份是：", ["乙方 (收款/干活方)", "甲方 (付款/验收方)"])
    st.info("💡 提示：系统将根据您的身份，通过【对抗性算法】找出对您最不利的条款。")

# ---------------------------------------------------------
# 3. 核心资产：价值连城的 Prompt (这里就是壁垒！)
# ---------------------------------------------------------
# 这是一个结构化 Prompt，强制 AI 像律师一样思考
system_prompt = """
你是一名拥有 20 年经验的中国商业合同律师，以“毒舌、敏锐、极度保护当事人”著称。
当前用户的身份是：【{role}】。

请对用户上传的合同文本进行【地毯式风险排查】。
你的目标是：找出所有可能导致用户【赔钱、干白工、背锅、被拖欠款项】的陷阱。

请严格按照以下 Markdown 格式输出审计报告：

# 📊 风险综合评估
- **综合风险指数**：(0-100分，分数越高越危险)
- **核心评价**：(用一句话犀利点评这份合同，例如“这是一份把乙方当奴隶的卖身契”)

---

# 🚨 致命风险 (必须修改，否则坚决不签)
*(请列出 1-3 个最致命的点)*
1. **【条款原文】**：...
2. **【律师解读】**：(大白话解释为什么这个坑爹，比如“这意味着对方可以无理由不给钱”)
3. **【修改话术】**：(直接写出一段可以直接复制发给对方的专业法律条款，要显得不卑不亢)

---

# ⚠️ 中度陷阱 (建议谈判)
*(列出 2-3 个坑)*
1. **【风险点】**：...
2. **【博弈建议】**：(教用户怎么跟对方谈，例如“可以用这点换取更高的预付款”)

---

# ✅ 最终建议
(一句话结论：签？不签？还是大改？)
"""

# ---------------------------------------------------------
# 4. 主战场：交互区
# ---------------------------------------------------------
contract_text = st.text_area("📄 请粘贴合同条款内容：", height=300, placeholder="在此处粘贴合同文本... \n例如：甲方有权随时单方面解除合同，且无需向乙方支付任何赔偿...")

if st.button("🚀 立即启动风险审计 (AI Lawyer)"):
    if not api_key:
        st.error("⚠️ 缺少启动密钥 (API Key)")
        st.stop()
    if not contract_text:
        st.warning("⚠️ 请先粘贴合同文本")
        st.stop()

    # -----------------------------------------------------
    # 5. 雷霆落地：调用阿里百炼
    # -----------------------------------------------------
    try:
        with st.spinner("⚖️ 正在逐字扫描条款陷阱... (阿里通义千问运算中)"):
            
            # 初始化模型 (重装坦克 Qwen-Plus)
            llm = ChatOpenAI(
                api_key=api_key,
                base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
                model="qwen-plus",  # 阿里性价比最高的模型
                temperature=0.3      # 低温度，保持法律严谨性
            )
            
            # 组装 Prompt
            prompt = ChatPromptTemplate.from_messages([
                ("system", system_prompt),
                ("user", "{text}")
            ])
            
            # 执行链
            chain = prompt | llm | StrOutputParser()
            result = chain.invoke({"role": user_role, "text": contract_text})
            
            # -------------------------------------------------
            # 6. 交付结果：把结果渲染出来
            # -------------------------------------------------
            st.success("✅ 审计完成！报告如下：")
            st.markdown(result)
            
            # -------------------------------------------------
            # 7. 增值服务：下载报告 (让这一刻变得像个交付)
            # -------------------------------------------------
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
            st.download_button(
                label="📥 下载审计报告 (Markdown)",
                data=result,
                file_name=f"合同风险审计报告_{timestamp}.md",
                mime="text/markdown"
            )

    except Exception as e:
        st.error(f"❌ 系统发生错误：{e}")
        st.info("如果是 401 错误，请检查您的 API Key 是否正确。")
