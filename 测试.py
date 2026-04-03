import streamlit as st

# 页面基础配置
st.set_page_config(page_title="继发性高血压筛查工具", layout="wide")
st.title("🧑⚕️ 继发性高血压标准化筛查工具")
st.caption("基于《2025版内分泌性高血压筛查专家共识》 | 仅供科研教学使用")

# --- 模块1：患者基础信息与高危特征采集 ---
st.header("1. 患者基础信息与高危特征评估")
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("年龄 (岁)", min_value=18, max_value=100, value=45)
    gender = st.selectbox("性别", ["男", "女"])
    bmi = st.number_input("BMI (kg/m²)", min_value=15.0, max_value=40.0, value=26.0)
    hp_course = st.selectbox("高血压病程", ["<1年", "1-5年", ">5年"])
    hp_level = st.selectbox("高血压分级", ["1级", "2级", "3级", "难治性高血压"])

with col2:
    hypokalemia = st.checkbox("合并自发性低钾血症")
    adrenal_mass = st.checkbox("发现肾上腺/垂体意外瘤")
    cushing_face = st.checkbox("存在库欣体貌")
    osa_high_risk = st.checkbox("OSA高危（打鼾/白天嗜睡）")
    family_history = st.checkbox("继发性高血压家族史")
    paroxysmal_symptom = st.checkbox("阵发性头痛/心悸/多汗")

# 高危人群识别
high_risk_flag = any([hypokalemia, adrenal_mass, cushing_face, osa_high_risk, family_history, paroxysmal_symptom,
                      hp_level == "难治性高血压"])
if high_risk_flag:
    st.warning("⚠️ 该患者为继发性高血压高危人群，建议启动规范筛查")
else:
    st.info("ℹ️ 该患者暂未提示高危特征，可先规律监测血压")

# --- 模块2：核心筛查路径引导 ---
if high_risk_flag and st.header("2. 分步筛查与结果解读"):
    st.subheader("第一步：原发性醛固酮增多症（原醛症）筛查")
    arr_input = st.radio("是否已完成ARR（醛固酮/肾素比值）检测？", ["否", "是"])
    if arr_input == "是":
        renin_type = st.selectbox("肾素检测类型", ["肾素活性 (PRA)", "肾素浓度 (DRC)"])
        arr_value = st.number_input("ARR计算结果", value=35.0)
        # 自动判读
        if (renin_type == "肾素活性 (PRA)" and arr_value > 30) or (renin_type == "肾素浓度 (DRC)" and arr_value > 2.0):
            st.error("🔴 ARR阳性，高度提示原醛症，建议进一步做分型检查（肾上腺CT+盐水负荷试验）")
        else:
            st.success("🟢 ARR阴性，暂不支持原醛症，继续下一步筛查")

    st.subheader("第二步：库欣综合征筛查")
    dex_1mg_result = st.radio("1mg过夜地塞米松抑制试验结果：", ["未做", "抑制达标（血皮质醇<1.8μg/dl）", "抑制未达标"])
    if dex_1mg_result == "抑制未达标":
        st.error("🔴 筛查阳性，建议进一步完善24h尿游离皮质醇、午夜血皮质醇明确诊断")
    elif dex_1mg_result == "抑制达标":
        st.success("🟢 可排除库欣综合征")

    st.subheader("第三步：嗜铬细胞瘤/副神经节瘤（PPGL）筛查")
    mn_result = st.radio("血浆游离MNs（甲氧基肾上腺素类）检测结果：", ["未做", "阴性", "阳性"])
    if mn_result == "阳性":
        st.error("🔴 筛查阳性，建议进一步做肾上腺CT/MRI定位，必要时功能显像")
    elif mn_result == "阴性":
        st.success("🟢 基本排除PPGL")

    st.subheader("第四步：阻塞性睡眠呼吸暂停（OSA）评估")
    stop_bang_score = st.slider("STOP-Bang问卷得分 (0-8分)", 0, 8, 2)
    if stop_bang_score >= 5:
        st.warning("🟠 OSA高风险，建议完善多导睡眠图监测")
    else:
        st.info("🟢 OSA低风险")

# --- 模块3：生成筛查报告 ---
st.header("3. 导出筛查总结")
if st.button("生成当前筛查总结报告"):
    st.subheader("📋 继发性高血压筛查总结报告")
    st.write(f"""
    **患者基本信息**：{age}岁 {gender}，BMI {bmi}，高血压病程：{hp_course}，分级：{hp_level}

    **高危特征**：{"存在高危因素" if high_risk_flag else "无明确高危因素"}
    """)
    st.info("报告可直接截图保存，用于教学/病例讨论")

st.divider()
st.markdown("⚠️ 本工具暂不做为临床诊断依据")
