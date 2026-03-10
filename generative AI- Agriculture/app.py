import { useState, useRef, useEffect } from "react";
import { Send, Sprout, Leaf } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import ChatMessage from "@/components/ChatMessage";
import { getAdvisorResponse, suggestedQuestions } from "@/lib/farmingAdvisor";
import farmHero from "@/assets/farm-hero.jpg";

interface Message {
  id: number;
  content: string;
  isUser: boolean;
}

const welcomeMessage = `## 🙏 Namaste! Welcome to Kisan Mitra

I'm your **digital farming advisor** for Indian agriculture. I can help with:

- **Crop guidance** — wheat, rice, cotton, sugarcane, vegetables
- **Pest & disease management** — organic and chemical solutions  
- **Soil health & fertilizers** — testing, manure, nutrients
- **Irrigation methods** — drip, sprinkler, water-saving tips
- **Government schemes** — PM-KISAN, subsidies, loans

Ask me anything about farming! 👇`;

const Index = () => {
  const [messages, setMessages] = useState<Message[]>([
    { id: 0, content: welcomeMessage, isUser: false },
  ]);
  const [input, setInput] = useState("");
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [showHero, setShowHero] = useState(true);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const sendMessage = (text: string) => {
    if (!text.trim()) return;
    setShowHero(false);
    const userMsg: Message = { id: Date.now(), content: text, isUser: true };
    const botResponse = getAdvisorResponse(text);
    const botMsg: Message = { id: Date.now() + 1, content: botResponse, isUser: false };
    setMessages(prev => [...prev, userMsg, botMsg]);
    setInput("");
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    sendMessage(input);
  };

  return (
    <div className="flex flex-col h-screen overflow-hidden">
      {/* Header */}
      <header className="flex items-center gap-3 px-4 py-3 bg-primary text-primary-foreground shadow-md z-10">
        <div className="w-10 h-10 rounded-full bg-primary-foreground/20 flex items-center justify-center">
          <Sprout size={22} />
        </div>
        <div>
          <h1 className="text-xl leading-tight">Kisan Mitra</h1>
          <p className="text-xs opacity-80 font-body">किसान मित्र — Your Farming Advisor</p>
        </div>
        <Leaf size={16} className="ml-auto opacity-60" />
      </header>

      {/* Hero banner (only initially) */}
      {showHero && (
        <div className="relative h-32 overflow-hidden flex-shrink-0">
          <img src={farmHero} alt="Indian farmland" className="w-full h-full object-cover" />
          <div className="absolute inset-0 bg-gradient-to-t from-background/90 to-transparent" />
          <p className="absolute bottom-3 left-4 text-sm font-medium text-foreground/80">
            🌾 Ask about crops, pests, soil, irrigation & government schemes
          </p>
        </div>
      )}

      {/* Messages area */}
      <div className="flex-1 overflow-y-auto px-4 py-4">
        {messages.map(msg => (
          <ChatMessage key={msg.id} content={msg.content} isUser={msg.isUser} />
        ))}
        <div ref={messagesEndRef} />
      </div>

      {/* Suggested questions */}
      {messages.length <= 1 && (
        <div className="px-4 pb-2 flex flex-wrap gap-2">
          {suggestedQuestions.map(q => (
            <button
              key={q}
              onClick={() => sendMessage(q)}
              className="text-xs px-3 py-1.5 rounded-full bg-secondary text-secondary-foreground hover:bg-accent hover:text-accent-foreground transition-colors border border-border"
            >
              {q}
            </button>
          ))}
        </div>
      )}

      {/* Input area */}
      <form onSubmit={handleSubmit} className="flex gap-2 p-4 border-t border-border bg-card">
        <Input
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="Ask about farming... (e.g., How to grow rice?)"
          className="flex-1 bg-background"
        />
        <Button type="submit" size="icon" disabled={!input.trim()}>
          <Send size={18} />
        </Button>
      </form>
    </div>
  );
};

export default Index;