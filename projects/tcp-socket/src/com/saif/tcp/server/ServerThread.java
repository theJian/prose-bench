package com.saif.tcp.server;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;

/**
 * Serves one client socket accepted by {@link Main}. The listener passes the
 * socket to the constructor and calls the inherited {@link #start()} method.
 * On the worker thread, {@link #run()} reads lines from that socket and sends
 * echoes back over it.
 */
public class ServerThread extends Thread {
    private Socket socket;

    /**
     * Retains the client's socket for the worker to read, write, and close.
     *
     * @param socket a connected client socket returned by the listener
     */
    public ServerThread(Socket socket) {
        this.socket = socket;
    }

    /**
     * Echoes each received line until a line lowercases to {@code exit} under
     * the default locale. The exit line ends the exchange without a reply.
     * At end of input the worker keeps looping and attempts to send the text
     * {@code null} on each iteration. Reports stream setup and read errors and
     * attempts to close the socket when the worker finishes. Write and close
     * errors are suppressed.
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
                // At EOF, readLine returns null. PrintWriter renders it as text
                // and suppresses write errors, allowing the loop to continue.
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
