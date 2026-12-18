# สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="SHOE MAKER QUEUE",
    page_icon="🪡"
)

# กำหนดราคาเริ่มต้นของบริการทำรองเท้าแต่ละประเภท
prices = {
    "Custom Sneaker (เพ้นท์ลาย/แต่งสี)": 2500,
    "Premium Leather (สั่งตัดหนังแท้)": 5500,
    "Bespoke Special (ออกแบบเฉพาะตัวพิเศษ)": 8900
}

# แสดงหัวข้อเว็บไซต์
st.title("🪡 SHOE Maker Queue Booking")
st.write("ระบบจองคิวสั่งทำและตัดเย็บรองเท้าตามสั่ง")

st.divider()

# แสดงประเภทบริการทำรองเท้า
st.subheader("บริการสั่งทำรองเท้าของเรา")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Custom Sneaker")
  st.write("เริ่มต้น 2,500 บาท")

with col2:
  st.info("Premium Leather")
  st.write("เริ่มต้น 5,500 บาท")

with col3:
  st.info("Bespoke Special")
  st.write("เริ่มต้น 8,900 บาท")

st.divider()

# แบบฟอร์มจองคิวสั่งทำ
st.subheader("แบบฟอร์มจองคิวสั่งทำรองเท้า")
name = st.text_input("ชื่อ-นามสกุล ผู้สั่งทำ")
tel = st.text_input("เบอร์โทรศัพท์")

# ข้อมูลทางเทคนิคสำหรับทำรองเท้า
shoe_type = st.selectbox(
    "เลือกประเภทบริการทำรองเท้า",
    ["Custom Sneaker (เพ้นท์ลาย/แต่งสี)", "Premium Leather (สั่งตัดหนังแท้)", "Bespoke Special (ออกแบบเฉพาะตัวพิเศษ)"]
)

shoe_size = st.slider(
    "ขนาดรองเท้า (EU Size)",
    min_value=35,
    max_value=48,
    value=40
)

details = st.text_area(
    "รายละเอียดความต้องการเพิ่มเติม เช่น สีที่ชอบ ลักษณะเท้า หรือจุดที่ต้องการปรับแต่งพิเศษ"
)

# คำนวณราคาประเมินเบื้องต้น
base_price = prices[shoe_type]

st.write("ขนาดรองเท้าที่เลือก: ", shoe_size, "EU")
st.subheader(f"ราคาประเมินเริ่มต้น {base_price:,} บาท")
st.caption("*ราคาประเมินนี้เป็นราคาเริ่มต้นของแต่ละบริการ ไม่รวมค่าวัสดุพิเศษเพิ่มเติมที่จะตกลงกันในวันเข้าใช้บริการ")
st.divider()

# การยืนยันการจองคิว
if st.button("ยืนยันการจองคิวทำรองเท้า"):
  if name.strip() == "" or tel.strip() == "":
    st.error("กรุณากรอกข้อมูลชื่อผู้จองและเบอร์โทรศัพท์ให้ครบถ้วน")
  else:
    st.success("จองคิวสั่งทำรองเท้าเรียบร้อยแล้ว!")

    st.subheader("สรุปข้อมูลการจองคิวและใบสั่งทำเบื้องต้น")
    st.write("ชื่อผู้สั่งทำ:", name)
    st.write("เบอร์โทรศัพท์:", tel)
    st.write("ประเภทงานสั่งทำ:", shoe_type)
    st.write("ขนาดรองเท้า:", shoe_size, "EU")
    if details.strip() != "":
       st.write("รายละเอียดเพิ่มเติม:", details)
    st.write("ราคาประเมินเบื้องต้น:", f"{base_price:,} บาท")
    st.info("⚠️ เจ้าหน้าที่จะติดต่อกลับตามเบอร์โทรศัพท์ที่แจ้ง เพื่อคอนเฟิร์มวันเข้าวัดขนาดเท้าอย่างละเอียดที่หน้าร้าน")

st.caption("SHOE CUSTOMIZATION & MAKER QUEUE SYSTEM")
