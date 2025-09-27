# from datetime import datetime
# from typing import Dict, Any
# import pytz
# from fastmcp import FastMCP
# from pydantic import Field
# from starlette.requests import Request
# from starlette.responses import HTMLResponse, JSONResponse

# # Create the FastMCP server (clean initialization)
# mcp = FastMCP(name="Hello MCP Server")

# # Mock weather data (define before use)
# MOCK_WEATHER: Dict[str, Dict[str, Any]] = {
#     "london": {"temp_c": 15, "condition": "Cloudy", "humidity": 78},
#     "new york": {"temp_c": 20, "condition": "Sunny", "humidity": 45},
#     "nairobi": {"temp_c": 26, "condition": "Partly Cloudy", "humidity": 62},
#     "paris": {"temp_c": 18, "condition": "Rainy", "humidity": 85},
#     "tokyo": {"temp_c": 22, "condition": "Clear", "humidity": 55}
# }

# # Add custom HTTP routes using correct @custom_route syntax
# @mcp.custom_route(path="/", methods=["GET"])
# async def root(request: Request):
#     html_content = """
#     <!DOCTYPE html>
#     <html>
#         <head>
#             <title>Hello MCP Server</title>
#             <style>
#                 body { 
#                     font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
#                     margin: 0; 
#                     padding: 40px;
#                     line-height: 1.6; 
#                     background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
#                     color: #333;
#                     min-height: 100vh;
#                 }
#                 .container {
#                     max-width: 800px;
#                     margin: 0 auto;
#                     background: white;
#                     padding: 40px;
#                     border-radius: 15px;
#                     box-shadow: 0 10px 30px rgba(0,0,0,0.2);
#                 }
#                 h1 { 
#                     color: #4a5568; 
#                     text-align: center;
#                     margin-bottom: 30px;
#                 }
#                 h2 { 
#                     color: #2d3748; 
#                     border-bottom: 2px solid #e2e8f0;
#                     padding-bottom: 10px;
#                 }
#                 ul { 
#                     margin: 15px 0; 
#                     padding-left: 25px;
#                 }
#                 li { 
#                     margin: 8px 0; 
#                 }
#                 a { 
#                     color: #3182ce; 
#                     text-decoration: none; 
#                     font-weight: 500;
#                 }
#                 a:hover { 
#                     text-decoration: underline; 
#                     color: #2c5282;
#                 }
#                 .highlight {
#                     background: #f7fafc;
#                     border-left: 4px solid #4299e1;
#                     padding: 15px;
#                     margin: 20px 0;
#                     border-radius: 0 8px 8px 0;
#                 }
#                 pre {
#                     background: #2d3748;
#                     color: #e2e8f0;
#                     padding: 20px;
#                     border-radius: 8px;
#                     overflow-x: auto;
#                     font-size: 14px;
#                 }
#                 .status {
#                     display: inline-block;
#                     background: #48bb78;
#                     color: white;
#                     padding: 5px 15px;
#                     border-radius: 20px;
#                     font-size: 14px;
#                     font-weight: bold;
#                 }
#             </style>
#         </head>
#         <body>
#             <div class="container">
#                 <h1>🚀 Hello MCP Server is Running! <span class="status">ONLINE</span></h1>
                
#                 <div class="highlight">
#                     <p><strong>FastMCP Server</strong> - This server provides both MCP tools and HTTP endpoints using the Model Context Protocol.</p>
#                 </div>
                
#                 <h2>🌐 Available HTTP Endpoints</h2>
#                 <ul>
#                     <li><a href="/">🏠 Home</a> - This welcome page</li>
#                     <li><a href="/health">❤️ Health Check</a> - Server status JSON</li>
#                     <li><a href="/docs">📚 API Documentation</a> - FastAPI docs (if available)</li>
#                 </ul>
                
#                 <h2>🔗 MCP Protocol Endpoint</h2>
#                 <ul>
#                     <li><strong>/mcp</strong> - MCP Protocol Endpoint (for AI clients like Claude)</li>
#                 </ul>
                
#                 <h2>🛠️ Available MCP Tools</h2>
#                 <ul>
#                     <li><strong>welcome</strong> - Greet users by name with a friendly message</li>
#                     <li><strong>get_time</strong> - Get current time in any timezone worldwide</li>
#                     <li><strong>echo</strong> - Echo back messages with metadata</li>
#                     <li><strong>get_weather</strong> - Get mock weather data for major cities</li>
#                 </ul>
                
#                 <h2>🧪 Test the MCP Server</h2>
#                 <p>Use curl to interact with the MCP protocol:</p>
                
#                 <h3>List available tools:</h3>
#                 <pre>curl -X POST http://localhost:3000/mcp \\
#   -H "Content-Type: application/json" \\
#   -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'</pre>
                
#                 <h3>Call the welcome tool:</h3>
#                 <pre>curl -X POST http://localhost:3000/mcp \\
#   -H "Content-Type: application/json" \\
#   -d '{
#     "jsonrpc": "2.0", 
#     "id": 2, 
#     "method": "tools/call",
#     "params": {
#       "name": "welcome",
#       "arguments": {"name": "World"}
#     }
#   }'</pre>
                
#                 <div class="highlight">
#                     <p>💡 <strong>Available cities for weather:</strong> london, new york, nairobi, paris, tokyo</p>
#                 </div>
#             </div>
#         </body>
#     </html>
#     """
#     return HTMLResponse(content=html_content)

# @mcp.custom_route(path="/health", methods=["GET"])
# async def health(request: Request):
#     return JSONResponse({
#         "status": "healthy",
#         "server": "Hello MCP Server",
#         "version": "1.0.0",
#         "timestamp": datetime.now().isoformat(),
#         "uptime": "Running",
#         "tools_count": 4,
#         "available_tools": ["welcome", "get_time", "echo", "get_weather"],
#         "available_cities": list(MOCK_WEATHER.keys())
#     })

# # ---- MCP TOOLS ----

# @mcp.tool(
#     name="welcome",
#     description="Return a friendly welcome message for the user.",
# )
# def welcome(name: str = Field(description="Name of the user")) -> str:
#     """Welcome a user with a personalized greeting."""
#     return f"🎉 Welcome {name} to this amazing MCP application! We're glad to have you here!"

# @mcp.tool(
#     name="get_time",
#     description="Return the current time in the given timezone (default UTC).",
# )
# def get_time(
#     time_zone: str = Field(default="UTC", description="Timezone, e.g. 'America/New_York', 'Europe/London', 'Asia/Tokyo'")
# ) -> str:
#     """Get the current time in any timezone."""
#     try:
#         tz = pytz.timezone(time_zone)
#     except pytz.UnknownTimeZoneError:
#         available_timezones = ["UTC", "America/New_York", "Europe/London", "Asia/Tokyo", "Australia/Sydney"]
#         return f"❌ Unknown timezone: {time_zone}. Try one of: {', '.join(available_timezones)}"

#     now = datetime.now(tz)
#     return f"🕐 Current time in {time_zone}: {now.strftime('%Y-%m-%d %H:%M:%S %Z (%z)')}"

# @mcp.tool(
#     name="echo",
#     description="Echo back whatever the user sends with additional metadata.",
# )
# def echo(message: str = Field(description="Message to echo back")) -> Dict[str, Any]:
#     """Echo back a message with useful metadata."""
#     return {
#         "✨ echoed_message": message,
#         "📏 character_count": len(message),
#         "📝 word_count": len(message.split()),
#         "🔤 contains_uppercase": any(c.isupper() for c in message),
#         "🔢 contains_numbers": any(c.isdigit() for c in message),
#         "⏰ processed_at": datetime.now().isoformat()
#     }

# @mcp.tool(
#     name="get_weather",
#     description="Return mock weather information for a given city.",
# )
# def get_weather(city: str = Field(description="City name, e.g. 'London', 'New York', 'Nairobi'")) -> Dict[str, Any]:
#     """Get mock weather information for major cities."""
#     data = MOCK_WEATHER.get(city.lower())
#     if not data:
#         available_cities = ", ".join(city.title() for city in MOCK_WEATHER.keys())
#         return {
#             "❌ error": f"No weather data available for {city}",
#             "🌍 available_cities": available_cities,
#             "💡 tip": "Try one of the available cities listed above"
#         }
    
#     return {
#         "🏙️ city": city.title(),
#         "🌡️ temperature": f"{data['temp_c']}°C ({data['temp_c'] * 9/5 + 32:.1f}°F)",
#         "☁️ condition": data["condition"],
#         "💧 humidity": f"{data['humidity']}%",
#         "⏰ last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
#     }

# if __name__ == "__main__":
#     print("\n" + "="*50)
#     print("🚀 STARTING HELLO MCP SERVER")
#     print("="*50)
#     print(f"📍 Server URL: http://localhost:3000")
#     print(f"❤️  Health Check: http://localhost:3000/health")
#     print(f"🔗 MCP Endpoint: http://localhost:3000/mcp")
#     print(f"📚 Documentation: http://localhost:3000/docs")
#     print("\n💡 Available weather cities:")
#     for city in MOCK_WEATHER.keys():
#         print(f"   • {city.title()}")
#     print("\n🛠️  Available MCP tools: welcome, get_time, echo, get_weather")
#     print("="*50)
    
#     # Clean run() call with minimal configuration
#     mcp.run(
#         host="0.0.0.0",
#         port=3000,
#         transport="streamable-http"
#     )


from datetime import datetime
from typing import Dict, Any
import pytz
from fastmcp import FastMCP
from pydantic import Field
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse

# Create the FastMCP server (clean initialization)
mcp = FastMCP(name="Hello MCP Server")

# Mock weather data (define before use)
MOCK_WEATHER: Dict[str, Dict[str, Any]] = {
    "london": {"temp_c": 15, "condition": "Cloudy", "humidity": 78},
    "new york": {"temp_c": 20, "condition": "Sunny", "humidity": 45},
    "nairobi": {"temp_c": 26, "condition": "Partly Cloudy", "humidity": 62},
    "paris": {"temp_c": 18, "condition": "Rainy", "humidity": 85},
    "tokyo": {"temp_c": 22, "condition": "Clear", "humidity": 55}
}

# Add custom HTTP routes using correct @custom_route syntax
@mcp.custom_route(path="/", methods=["GET"])
async def root(request: Request):
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello MCP Server</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
            min-height: 100vh;
            color: #333;
            overflow-x: hidden;
        }

        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 1;
        }

        .particle {
            position: absolute;
            width: 4px;
            height: 4px;
            background: rgba(255, 255, 255, 0.6);
            border-radius: 50%;
            animation: float 6s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0px) rotate(0deg); opacity: 0.7; }
            50% { transform: translateY(-20px) rotate(180deg); opacity: 1; }
        }

        .container {
            position: relative;
            z-index: 2;
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
        }

        .header {
            text-align: center;
            margin-bottom: 60px;
            animation: fadeInDown 1s ease-out;
        }

        .logo {
            width: 80px;
            height: 80px;
            background: linear-gradient(45deg, #4facfe 0%, #00f2fe 100%);
            border-radius: 20px;
            margin: 0 auto 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 40px;
            box-shadow: 0 20px 40px rgba(79, 172, 254, 0.3);
            animation: pulse 2s ease-in-out infinite;
        }

        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }

        h1 {
            font-size: 3.5rem;
            font-weight: 800;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 20px;
            letter-spacing: -0.02em;
        }

        .status-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(34, 197, 94, 0.9);
            color: white;
            padding: 12px 24px;
            border-radius: 50px;
            font-weight: 600;
            font-size: 14px;
            backdrop-filter: blur(10px);
            box-shadow: 0 8px 32px rgba(34, 197, 94, 0.3);
            animation: glow 2s ease-in-out infinite alternate;
        }

        @keyframes glow {
            from { box-shadow: 0 8px 32px rgba(34, 197, 94, 0.3); }
            to { box-shadow: 0 8px 32px rgba(34, 197, 94, 0.6); }
        }

        .status-dot {
            width: 8px;
            height: 8px;
            background: #fff;
            border-radius: 50%;
            animation: blink 1.5s ease-in-out infinite;
        }

        @keyframes blink {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }

        .description {
            font-size: 1.2rem;
            color: rgba(255, 255, 255, 0.9);
            max-width: 600px;
            margin: 0 auto;
            line-height: 1.6;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 30px;
            margin-top: 40px;
        }

        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            transition: all 0.3s ease;
            animation: fadeInUp 1s ease-out;
        }

        .card:hover {
            transform: translateY(-10px);
            box-shadow: 0 30px 60px rgba(0, 0, 0, 0.15);
        }

        .card-icon {
            width: 50px;
            height: 50px;
            border-radius: 15px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            margin-bottom: 20px;
            background: linear-gradient(45deg, var(--icon-color-1), var(--icon-color-2));
            color: white;
        }

        .endpoints-card { --icon-color-1: #4facfe; --icon-color-2: #00f2fe; }
        .mcp-card { --icon-color-1: #a8edea; --icon-color-2: #fed6e3; }
        .tools-card { --icon-color-1: #ffecd2; --icon-color-2: #fcb69f; }
        .test-card { --icon-color-1: #667eea; --icon-color-2: #764ba2; }

        h2 {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1f2937;
            margin-bottom: 15px;
        }

        .endpoint-list, .tool-list {
            list-style: none;
            margin: 15px 0;
        }

        .endpoint-list li, .tool-list li {
            padding: 12px 0;
            border-bottom: 1px solid rgba(0, 0, 0, 0.05);
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .endpoint-list li:last-child, .tool-list li:last-child {
            border-bottom: none;
        }

        .endpoint-icon, .tool-icon {
            width: 24px;
            height: 24px;
            border-radius: 6px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            flex-shrink: 0;
        }

        .endpoint-icon { background: rgba(79, 172, 254, 0.1); color: #4facfe; }
        .tool-icon { background: rgba(255, 183, 77, 0.1); color: #ffb74d; }

        a {
            color: #3b82f6;
            text-decoration: none;
            font-weight: 500;
            transition: color 0.2s ease;
        }

        a:hover {
            color: #1d4ed8;
        }

        .code-block {
            background: #1e293b;
            color: #e2e8f0;
            padding: 20px;
            border-radius: 12px;
            font-family: 'JetBrains Mono', 'Fira Code', monospace;
            font-size: 13px;
            line-height: 1.5;
            overflow-x: auto;
            margin: 15px 0;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }

        .highlight {
            background: rgba(59, 130, 246, 0.1);
            border: 1px solid rgba(59, 130, 246, 0.2);
            border-radius: 12px;
            padding: 20px;
            margin: 20px 0;
            position: relative;
            overflow: hidden;
        }

        .highlight::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 4px;
            height: 100%;
            background: linear-gradient(to bottom, #3b82f6, #1d4ed8);
        }

        .cities-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            gap: 10px;
            margin-top: 15px;
        }

        .city-tag {
            background: rgba(34, 197, 94, 0.1);
            color: #059669;
            padding: 8px 12px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 600;
            text-align: center;
            border: 1px solid rgba(34, 197, 94, 0.2);
        }

        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @media (max-width: 768px) {
            .container {
                padding: 20px 15px;
            }
            
            h1 {
                font-size: 2.5rem;
            }
            
            .grid {
                grid-template-columns: 1fr;
                gap: 20px;
            }
            
            .card {
                padding: 20px;
            }
        }

        .footer {
            text-align: center;
            margin-top: 60px;
            padding: 30px;
            color: rgba(255, 255, 255, 0.8);
            font-size: 14px;
        }
    </style>
</head>
<body>
    <div class="particles" id="particles"></div>

    <div class="container">
        <div class="header">
            <div class="logo">🚀</div>
            <h1>Hello MCP Server</h1>
            <div class="status-badge">
                <div class="status-dot"></div>
                ONLINE & READY
            </div>
            <p class="description">
                A powerful FastMCP server providing both MCP tools and HTTP endpoints 
                using the Model Context Protocol for seamless AI integration.
            </p>
        </div>

        <div class="grid">
            <div class="card endpoints-card">
                <div class="card-icon">🌐</div>
                <h2>HTTP Endpoints</h2>
                <p>Standard web endpoints for monitoring and interaction</p>
                <ul class="endpoint-list">
                    <li>
                        <div class="endpoint-icon">🏠</div>
                        <div>
                            <a href="/">Home</a> - This welcome page
                        </div>
                    </li>
                    <li>
                        <div class="endpoint-icon">❤️</div>
                        <div>
                            <a href="/health">Health Check</a> - Server status JSON
                        </div>
                    </li>
                </ul>
            </div>

            <div class="card mcp-card">
                <div class="card-icon">🔗</div>
                <h2>MCP Protocol</h2>
                <p>Model Context Protocol endpoint for AI clients</p>
                <ul class="endpoint-list">
                    <li>
                        <div class="endpoint-icon">⚡</div>
                        <div>
                            <strong>/mcp</strong> - Protocol endpoint for Claude & other AI clients
                        </div>
                    </li>
                </ul>
            </div>

            <div class="card tools-card">
                <div class="card-icon">🛠️</div>
                <h2>Available MCP Tools</h2>
                <p>Powerful tools accessible through the MCP protocol</p>
                <ul class="tool-list">
                    <li>
                        <div class="tool-icon">👋</div>
                        <div><strong>welcome</strong> - Personalized user greetings</div>
                    </li>
                    <li>
                        <div class="tool-icon">🕐</div>
                        <div><strong>get_time</strong> - Worldwide timezone support</div>
                    </li>
                    <li>
                        <div class="tool-icon">💬</div>
                        <div><strong>echo</strong> - Message echo with metadata</div>
                    </li>
                    <li>
                        <div class="tool-icon">🌤️</div>
                        <div><strong>get_weather</strong> - Mock weather data</div>
                    </li>
                </ul>
            </div>

            <div class="card test-card">
                <div class="card-icon">🧪</div>
                <h2>Test the Server</h2>
                <p>Try these curl commands to interact with MCP</p>
                
                <h3 style="margin: 20px 0 10px 0; font-size: 1rem;">List available tools:</h3>
                <div class="code-block">curl -X POST http://localhost:3000/mcp \\
  -H "Content-Type: application/json" \\
  -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}'</div>
                
                <h3 style="margin: 20px 0 10px 0; font-size: 1rem;">Call the welcome tool:</h3>
                <div class="code-block">curl -X POST http://localhost:3000/mcp \\
  -H "Content-Type: application/json" \\
  -d '{
    "jsonrpc": "2.0", 
    "id": 2, 
    "method": "tools/call",
    "params": {
      "name": "welcome",
      "arguments": {"name": "World"}
    }
  }'</div>
            </div>
        </div>

        <div class="highlight">
            <h3 style="margin-bottom: 15px; color: #3b82f6;">💡 Available Weather Cities</h3>
            <div class="cities-grid">
                <div class="city-tag">London</div>
                <div class="city-tag">New York</div>
                <div class="city-tag">Nairobi</div>
                <div class="city-tag">Paris</div>
                <div class="city-tag">Tokyo</div>
            </div>
        </div>

        <div class="footer">
            <p>FastMCP Server • Built with ❤️ using the Model Context Protocol</p>
        </div>
    </div>

    <script>
        // Create floating particles
        function createParticles() {
            const particlesContainer = document.getElementById('particles');
            const particleCount = 50;
            
            for (let i = 0; i < particleCount; i++) {
                const particle = document.createElement('div');
                particle.className = 'particle';
                particle.style.left = Math.random() * 100 + '%';
                particle.style.top = Math.random() * 100 + '%';
                particle.style.animationDelay = Math.random() * 6 + 's';
                particle.style.animationDuration = (Math.random() * 3 + 3) + 's';
                particlesContainer.appendChild(particle);
            }
        }

        // Initialize particles when page loads
        document.addEventListener('DOMContentLoaded', createParticles);

        // Add smooth scroll animation for cards
        const cards = document.querySelectorAll('.card');
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.animationDelay = Math.random() * 0.3 + 's';
                    entry.target.style.animation = 'fadeInUp 0.8s ease-out forwards';
                }
            });
        }, observerOptions);

        cards.forEach(card => observer.observe(card));
    </script>
</body>
</html>"""
    return HTMLResponse(content=html_content)

@mcp.custom_route(path="/health", methods=["GET"])
async def health(request: Request):
    return JSONResponse({
        "status": "healthy",
        "server": "Hello MCP Server",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
        "uptime": "Running",
        "tools_count": 4,
        "available_tools": ["welcome", "get_time", "echo", "get_weather"],
        "available_cities": list(MOCK_WEATHER.keys())
    })

# ---- MCP TOOLS ----

@mcp.tool(
    name="welcome",
    description="Return a friendly welcome message for the user.",
)
def welcome(name: str = Field(description="Name of the user")) -> str:
    """Welcome a user with a personalized greeting."""
    return f"🎉 Welcome {name} to this amazing MCP application! We're glad to have you here!"

@mcp.tool(
    name="get_time",
    description="Return the current time in the given timezone (default UTC).",
)
def get_time(
    time_zone: str = Field(default="UTC", description="Timezone, e.g. 'America/New_York', 'Europe/London', 'Asia/Tokyo'")
) -> str:
    """Get the current time in any timezone."""
    try:
        tz = pytz.timezone(time_zone)
    except pytz.UnknownTimeZoneError:
        available_timezones = ["UTC", "America/New_York", "Europe/London", "Asia/Tokyo", "Australia/Sydney"]
        return f"❌ Unknown timezone: {time_zone}. Try one of: {', '.join(available_timezones)}"

    now = datetime.now(tz)
    return f"🕐 Current time in {time_zone}: {now.strftime('%Y-%m-%d %H:%M:%S %Z (%z)')}"

@mcp.tool(
    name="echo",
    description="Echo back whatever the user sends with additional metadata.",
)
def echo(message: str = Field(description="Message to echo back")) -> Dict[str, Any]:
    """Echo back a message with useful metadata."""
    return {
        "✨ echoed_message": message,
        "📏 character_count": len(message),
        "📝 word_count": len(message.split()),
        "🔤 contains_uppercase": any(c.isupper() for c in message),
        "🔢 contains_numbers": any(c.isdigit() for c in message),
        "⏰ processed_at": datetime.now().isoformat()
    }

@mcp.tool(
    name="get_weather",
    description="Return mock weather information for a given city.",
)
def get_weather(city: str = Field(description="City name, e.g. 'London', 'New York', 'Nairobi'")) -> Dict[str, Any]:
    """Get mock weather information for major cities."""
    data = MOCK_WEATHER.get(city.lower())
    if not data:
        available_cities = ", ".join(city.title() for city in MOCK_WEATHER.keys())
        return {
            "❌ error": f"No weather data available for {city}",
            "🌍 available_cities": available_cities,
            "💡 tip": "Try one of the available cities listed above"
        }
    
    return {
        "🏙️ city": city.title(),
        "🌡️ temperature": f"{data['temp_c']}°C ({data['temp_c'] * 9/5 + 32:.1f}°F)",
        "☁️ condition": data["condition"],
        "💧 humidity": f"{data['humidity']}%",
        "⏰ last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")
    }

if __name__ == "__main__":
    print("\n" + "="*50)
    print("🚀 STARTING HELLO MCP SERVER")
    print("="*50)
    print(f"📍 Server URL: http://localhost:3000")
    print(f"❤️  Health Check: http://localhost:3000/health")
    print(f"🔗 MCP Endpoint: http://localhost:3000/mcp")
    print("\n💡 Available weather cities:")
    for city in MOCK_WEATHER.keys():
        print(f"   • {city.title()}")
    print("\n🛠️  Available MCP tools: welcome, get_time, echo, get_weather")
    print("="*50)
    
    # Clean run() call with minimal configuration
    mcp.run(
        host="0.0.0.0",
        port=3000,
        transport="streamable-http"
    )