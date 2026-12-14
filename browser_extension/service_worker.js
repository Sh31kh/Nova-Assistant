
const BRIDGE_URL = "ws://127.0.0.1:8766";
const RECONNECT_ALARM = "nova-bridge-reconnect";

let socket = null;
let reconnectTimer = null;
let reconnectDelay = 1000;

function connect() {
    if (socket && (
        socket.readyState === WebSocket.OPEN ||
        socket.readyState === WebSocket.CONNECTING
    )) {
        return;
    }

    console.log("[NOVA] Connecting to browser bridge...");

    const ws = new WebSocket(BRIDGE_URL);
    socket = ws;

    ws.onopen = () => {
        if (socket !== ws) return;

        console.log("[NOVA] Connected to browser bridge.");
        reconnectDelay = 1000;

        const browserName = navigator.userAgent.includes("OPR/")
            ? "opera"
            : "chrome";

        ws.send(JSON.stringify({
            type: "register",
            client: "nova_browser",
            browser: browserName
        }));
    };

    ws.onmessage = async (event) => {
        if (socket !== ws) return;

        let message;

        try {
            message = JSON.parse(event.data);
        } catch {
            console.error("[NOVA] Invalid bridge message.");
            return;
        }

        if (message.type !== "command") return;

        const result = await handleCommand(message);

        if (socket === ws && ws.readyState === WebSocket.OPEN) {
            ws.send(JSON.stringify({
                type: "response",
                request_id: message.request_id,
                ...result
            }));
        }
    };

    ws.onclose = () => {
        if (socket !== ws) return;

        console.log("[NOVA] Bridge disconnected.");
        socket = null;
        scheduleReconnect();
    };

    ws.onerror = (error) => {
        console.error("[NOVA] WebSocket error:", error);
        ws.close();
    };
}

function scheduleReconnect() {
    if (reconnectTimer) return;

    reconnectTimer = setTimeout(() => {
        reconnectTimer = null;
        connect();

        reconnectDelay = Math.min(
            reconnectDelay * 2,
            30000
        );
    }, reconnectDelay);
}

async function handleCommand(message) {
    try {
        switch (message.command) {
            case "get_tabs":
                return await getTabs();

            case "close_tab":
                return await closeTab(message.args);

            default:
                return {
                    success: false,
                    error: "Unsupported browser command"
                };
        }
    } catch (error) {
        return {
            success: false,
            error: error.message
        };
    }
}

async function getTabs() {
    const tabs = await chrome.tabs.query({});

    return {
        success: true,
        tabs: tabs.map(tab => ({
            id: tab.id,
            title: tab.title || "",
            url: tab.url || "",
            active: tab.active,
            windowId: tab.windowId
        }))
    };
}

async function closeTab(args) {
    const tabId = args?.tab_id;

    if (!Number.isInteger(tabId)) {
        return {
            success: false,
            error: "A valid tab ID is required"
        };
    }

    await chrome.tabs.get(tabId);
    await chrome.tabs.remove(tabId);

    return {
        success: true,
        message: "Tab closed",
        tab_id: tabId
    };
}

// Periodically wake the service worker and check the bridge.
chrome.alarms.create(RECONNECT_ALARM, {
    periodInMinutes: 0.5
});

chrome.alarms.onAlarm.addListener((alarm) => {
    if (alarm.name !== RECONNECT_ALARM) return;

    if (!socket || socket.readyState === WebSocket.CLOSED) {
        connect();
    }
});

connect();
