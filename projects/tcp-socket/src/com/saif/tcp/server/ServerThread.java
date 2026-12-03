package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Owns one accepted client socket. The server starts this thread to run the
 * line-based echo loop independently of the listener and other clients.
 */
public class ServerThread extends Thread {
    private final Socket socket;

    /**
     * Takes ownership of a connected socket. Call {@link #start()} to begin
     * handling the client and let the worker close the socket when it finishes.
     *
     * @param socket the accepted client socket
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Reads and echoes client lines until a line lowercases to {@code exit}.
     * The exit line receives no echo. The worker closes its socket on exit or
     * read failure and logs I/O errors from opening the streams or reading.
     * If the peer closes its output without sending {@code exit}, the loop
     * keeps reading and attempting to write the literal {@code null}.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String line = input.readLine();
                if (line != null && line.toLowerCase().equals("exit")) {
                    break;
                }
                output.println(line);
            }
        } catch (IOException e) {
            System.out.println("Oops: " + e.getMessage());
        } finally {
            try {
                socket.close();
            } catch (IOException ignored) {
            }
        }
    }
}
