package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/** Handles one line-based echo session on a socket accepted by {@link Main}. */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Takes ownership of an accepted socket. Call {@link #start()} to begin
     * serving the client on this thread.
     *
     * @param socket connected socket that this worker closes when it finishes
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each line until its lowercase form is {@code exit}. The exit
     * line ends the session without a reply. The worker tries to close the socket
     * on exit or an I/O exception.
     *
     * <p>If the client closes its output without sending {@code exit}, the
     * worker keeps attempting to send the text {@code null} after each
     * end-of-stream read.
     */
    @Override
    public void run() {
        try {
            System.out.println("Client Connected");

            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);

            while (true) {
                String inputString = input.readLine();
                if (inputString != null && inputString.toLowerCase().equals("exit")) {
                    break;
                }
                output.println(inputString);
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
