"""Line icons drawn as small inline images."""
import base64

ICONS = {
    "calendar": "<rect x='3' y='4' width='18' height='18' rx='2'/><path d='M8 2v4M16 2v4M3 10h18M8 14h0M12 14h0M16 14h0M8 18h0M12 18h0M16 18h0'/>",
    "clock": "<circle cx='12' cy='12' r='10'/><path d='M12 7v5l-3 3'/>",
    "bulb": "<path d='M9 18h6M10 22h4M15 14c.2-1 .7-1.7 1.5-2.5A6 6 0 1 0 7.500 11.500c.8.8 1.3 1.500 1.500 2.500'/>",
    "shield": "<path d='M20 13c0 5-3.500 7.500-8 9-4.500-1.500-8-4-8-9V5l8-3 8 3z'/><path d='m9 12 2 2 4-4'/>",
    "alert": "<path d='M20 13c0 5-3.500 7.500-8 9-4.500-1.500-8-4-8-9V5l8-3 8 3z'/><path d='M12 8v4M12 16h0'/>",
    "pin": "<path d='M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z'/><circle cx='12' cy='10' r='3'/>",
    "hospital": "<path d='M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18zM6 12H3v10h18V12h-3M12 6v5M9.500 8.500h5M10 16h4M10 19h4'/>",
    "phone": "<path d='M22 17v3a2 2 0 0 1-2 2A18 18 0 0 1 2 4a2 2 0 0 1 2-2h3l2 5-2.500 1.500a12 12 0 0 0 7 7L15 13l5 2z'/>",
    "nav": "<path d='M3 11 22 2l-9 19-2-8z' fill='currentColor'/>",
}

def icon(name, color="#5ad7ff", size=22):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{color}' color='{color}' "
           f"stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>{ICONS[name]}</svg>")
    data = base64.b64encode(svg.encode()).decode()
    return f"<img src='data:image/svg+xml;base64,{data}' style='width:{size}px;height:{size}px;vertical-align:middle'>"
