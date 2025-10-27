from speedtest import Speedtest
from flask import Flask, jsonify, send_from_directory, current_app

# serve files from project folder so index.html, style.css load correctly
app = Flask(__name__, static_folder='.', static_url_path='')

@app.route('/')
def index():
    return current_app.send_static_file('index.html')

@app.route('/speedtest', methods=['GET'])
def speedtest_route():
    try:
        st = Speedtest()
        st.get_servers()            # discover servers
        st.get_best_server()        # pick best server
        download_bps = st.download()
        upload_bps = st.upload()
        # convert to Mbps
        download_mbps = download_bps / 1_000_000
        upload_mbps = upload_bps / 1_000_000
        total_mbps = download_mbps + upload_mbps
        ping_ms = getattr(st.results, 'ping', None)

        print(f"Download Speed: {download_mbps:.2f} Mbps")
        print(f"Upload Speed: {upload_mbps:.2f} Mbps")
        print(f"Total (DL+UL): {total_mbps:.2f} Mbps")
        if ping_ms is not None:
            print(f"Ping: {ping_ms:.2f} ms")

        return jsonify({
            'download_speed_mbps': round(download_mbps, 2),
            'upload_speed_mbps': round(upload_mbps, 2),
            'total_speed_mbps': round(total_mbps, 2),
            'ping': round(ping_ms, 2) if ping_ms is not None else None
        })
    except Exception as e:
        print("Speedtest error:", e)
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # run on default Flask port 5000; change host/port if needed
    app.run(debug=True)


