import { useCurrentFrame, interpolate } from "remotion";

// 天空渐变背景
const Sky: React.CSSProperties = {
  width: "100%",
  height: "100%",
  background: "linear-gradient(180deg, #4A90D9 0%, #87CEEB 50%, #E0F0FF 100%)",
};

// 云朵组件
const Cloud = ({ scale, x, y, opacity = 0.8 }: { scale: number; x: number; y: number; opacity?: number }) => (
  <div
    style={{
      position: "absolute",
      left: x,
      top: y,
      width: 200 * scale,
      height: 80 * scale,
      opacity,
    }}
  >
    <svg viewBox="0 0 200 80" width={200 * scale} height={80 * scale}>
      <ellipse cx="60" cy="55" rx="50" ry="25" fill="white" />
      <ellipse cx="100" cy="45" rx="55" ry="30" fill="white" />
      <ellipse cx="140" cy="55" rx="45" ry="22" fill="white" />
    </svg>
  </div>
);

export const BirdScene = () => {
  const frame = useCurrentFrame();

  // 鸟的位置：从左飞到右
  const birdX = interpolate(frame, [0, 150], [-150, 2100]);
  const birdY = interpolate(frame, [0, 50, 100, 150], [300, 250, 280, 220], {
    extrapolateRight: "clamp",
  });

  // 翅膀扇动角度
  const wingUp = Math.sin(frame * 0.4) * 35;
  const wingDown = Math.sin(frame * 0.4 + Math.PI) * 35;

  // 云朵缓慢飘动
  const cloud1X = interpolate(frame, [0, 150], [100, 400]);
  const cloud2X = interpolate(frame, [0, 150], [600, 200]);
  const cloud3X = interpolate(frame, [0, 150], [1200, 900]);

  return (
    <div style={Sky}>
      {/* 云朵 */}
      <Cloud scale={1.2} x={cloud1X} y={100} opacity={0.7} />
      <Cloud scale={0.8} x={cloud2X} y={200} opacity={0.5} />
      <Cloud scale={1.5} x={cloud3X} y={50} opacity={0.6} />
      <Cloud scale={1.0} x={800} y={400} opacity={0.4} />

      {/* 太阳 */}
      <div
        style={{
          position: "absolute",
          right: 150,
          top: 60,
          width: 80,
          height: 80,
          borderRadius: "50%",
          background: "radial-gradient(circle, #FFE066, #FFB800)",
          boxShadow: "0 0 60px #FFB800",
        }}
      />

      {/* 小鸟 SVG */}
      <div
        style={{
          position: "absolute",
          left: birdX,
          top: birdY,
          width: 120,
          height: 80,
        }}
      >
        <svg viewBox="0 0 120 80" width={120} height={80}>
          {/* 身体 */}
          <ellipse cx="50" cy="45" rx="18" ry="10" fill="#4A3728" />

          {/* 上翅膀 */}
          <path
            d="M35,36 Q20,10 5,25 Q20,30 35,36"
            fill="#5C4A3A"
            transform={`rotate(${wingUp}, 35, 36)`}
            style={{ transformOrigin: "35px 36px" }}
          />
          <path
            d="M35,36 Q20,50 5,60 Q20,48 35,36"
            fill="#6B5B4B"
            transform={`rotate(${wingDown}, 35, 36)`}
            style={{ transformOrigin: "35px 36px" }}
          />

          {/* 尾巴 */}
          <path d="M65,40 L85,30 L80,45 Z" fill="#4A3728" />

          {/* 头部 */}
          <circle cx="35" cy="40" r="8" fill="#5C4A3A" />

          {/* 眼睛 */}
          <circle cx="33" cy="38" r="2.5" fill="white" />
          <circle cx="33" cy="38" r="1.2" fill="#222" />

          {/* 鸟喙 */}
          <path d="M27,40 L18,38 L27,43 Z" fill="#FF8C00" />
        </svg>
      </div>
    </div>
  );
};
