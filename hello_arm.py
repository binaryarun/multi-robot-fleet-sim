import mujoco

# A box above a floor. Gravity pulls it down.
model = mujoco.MjModel.from_xml_string("""
<mujoco>
  <worldbody>
    <light pos="0 0 3"/>
    <geom type="plane" size="1 1 0.1"/>
    <body pos="0 0 0.5">
      <joint type="free"/>
      <geom type="box" size="0.1 0.1 0.1" rgba="0.2 0.6 1 1"/>
    </body>
  </worldbody>
</mujoco>
""")

data = mujoco.MjData(model)
for _ in range(1000):          # 1,000 small time steps
    mujoco.mj_step(model, data)

print("Box height:", round(data.qpos[2], 3))
