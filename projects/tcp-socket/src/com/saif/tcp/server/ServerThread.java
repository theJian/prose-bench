package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Writes one echo line to the same client for each ordinary request line.
 * The {@link Main server listener} passes the accepted socket to
 * {@link #ServerThread(Socket)}, and the worker takes ownership of it. Call the
 * inherited {@link #start()} to run the session on its own thread.
 *
 * <p>The {@code exit} command ends the {@link #run() session loop}. Socket EOF
 * leaves the worker running.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Creates a worker for a connected client. Leave the socket open for the worker.
     *
     * @param socket the connected client socket
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each line unchanged. A line that lowercases to {@code exit} in the
     * default locale ends the session without a reply.
     *
     * <p>An I/O error during stream setup or a read ends the session and is
     * printed. The worker attempts to close the socket on exit. Write and close
     * errors go unreported.
     *
     * <p>When a socket read reaches end of stream, the worker keeps running.
     * Each read at end of stream triggers another attempt to send the literal
     * {@code null}.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader requests = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter replies = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String requestLine = requests.readLine();
                if (requestLine != null && requestLine.toLowerCase().equals("exit")) {
                    break;
                }
                replies.println(requestLine);
            }
        } catch (IOException e) {
            System.out.println("Oops: " + e.getMessage());
        } finally {
            try {
                socket.close();
            } catch (IOException e) {

            }
        }

    }
}
